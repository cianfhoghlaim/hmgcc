"""OASIS OpenDocument Text v1.3 (`.odt`) Exporter for Defence Wargaming Transcripts (`a176bba9`).

Generates valid, self-contained `.odt` ZIP archives conforming to OASIS ODF 1.3:
  1. First ZIP entry `mimetype` stored uncompressed (`ZIP_STORED`) containing
     `application/vnd.oasis.opendocument.text`.
  2. `META-INF/manifest.xml` registering root document, `content.xml`, `styles.xml`, `meta.xml`.
  3. `meta.xml` with `UK OFFICIAL` protective marking and session summary properties.
  4. `styles.xml` with UKIC-aligned paragraph & speaker-table styles.
  5. `content.xml` with structured Exercise Header, Active Speaker Roster Summary,
     and chronological PII-redacted, MoD-acronym-normalized speaker turns.
"""

from __future__ import annotations

import xml.etree.ElementTree as ET
import zipfile
from collections.abc import Sequence
from datetime import UTC, datetime
from html import escape
from pathlib import Path
from typing import Any

from .models import DiarizedTranscriptTurn, WargamingSessionSummary

ODT_MIMETYPE = "application/vnd.oasis.opendocument.text"


def _format_mm_ss(seconds: float) -> str:
    mins = int(seconds // 60)
    secs = seconds - mins * 60
    return f"{mins:02d}:{secs:05.2f}"


def _build_manifest_xml() -> str:
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<manifest:manifest xmlns:manifest="urn:oasis:names:tc:opendocument:xmlns:manifest:1.0" '
        'manifest:version="1.3">\n'
        f'  <manifest:file-entry manifest:full-path="/" manifest:version="1.3" manifest:media-type="{ODT_MIMETYPE}"/>\n'
        '  <manifest:file-entry manifest:full-path="content.xml" manifest:media-type="text/xml"/>\n'
        '  <manifest:file-entry manifest:full-path="styles.xml" manifest:media-type="text/xml"/>\n'
        '  <manifest:file-entry manifest:full-path="meta.xml" manifest:media-type="text/xml"/>\n'
        "</manifest:manifest>\n"
    )


def _build_meta_xml(summary: WargamingSessionSummary) -> str:
    ts = datetime.now(UTC).isoformat()
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<office:document-meta '
        'xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0" '
        'xmlns:dc="http://purl.org/dc/elements/1.1/" '
        'xmlns:meta="urn:oasis:names:tc:opendocument:xmlns:meta:1.0" '
        'office:version="1.3">\n'
        "  <office:meta>\n"
        f"    <dc:title>{escape(summary.classification)} — {escape(summary.exercise_name)}</dc:title>\n"
        f"    <dc:subject>HMGCC/jHub Wired Wargaming Transcript ({escape(summary.session_id)})</dc:subject>\n"
        f"    <meta:creation-date>{escape(ts)}</meta:creation-date>\n"
        "  </office:meta>\n"
        "</office:document-meta>\n"
    )


def _build_styles_xml() -> str:
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<office:document-styles '
        'xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0" '
        'xmlns:style="urn:oasis:names:tc:opendocument:xmlns:style:1.0" '
        'xmlns:fo="urn:oasis:names:tc:opendocument:xmlns:xsl-fo-compatible:1.0" '
        'office:version="1.3">\n'
        "  <office:styles>\n"
        '    <style:style style:name="OfficialBanner" style:family="paragraph">\n'
        '      <style:text-properties fo:font-weight="bold" fo:color="#2b71c7"/>\n'
        "    </style:style>\n"
        '    <style:style style:name="TranscriptTurn" style:family="paragraph">\n'
        '      <style:paragraph-properties fo:margin-bottom="0.12cm"/>\n'
        "    </style:style>\n"
        "  </office:styles>\n"
        "</office:document-styles>\n"
    )


def _build_content_xml(
    summary: WargamingSessionSummary,
    turns: Sequence[DiarizedTranscriptTurn],
) -> str:
    lines: list[str] = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<office:document-content '
        'xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0" '
        'xmlns:text="urn:oasis:names:tc:opendocument:xmlns:text:1.0" '
        'xmlns:table="urn:oasis:names:tc:opendocument:xmlns:table:1.0" '
        'xmlns:style="urn:oasis:names:tc:opendocument:xmlns:style:1.0" '
        'office:version="1.3">',
        "  <office:body>",
        "    <office:text>",
        f'      <text:p text:style-name="OfficialBanner">UK {escape(summary.classification)} // WIRED AIR-GAPPED DEFENCE WARGAMING TRANSCRIPT</text:p>',
        f'      <text:h text:outline-level="1">{escape(summary.exercise_name)} ({escape(summary.session_id)})</text:h>',
        (
            f"      <text:p>Roster Size: {summary.roster_size} players | "
            f"Active Diarized Speakers: {summary.distinct_active_speakers} | "
            f"Total Turns: {summary.total_turns} | "
            f"Mean ASR Confidence: {summary.mean_transcription_confidence:.1%} | "
            f"Mean Speaker Confidence: {summary.mean_speaker_confidence:.1%} | "
            f"MoD Acronyms Normalized: {summary.acronyms_normalized_count} | "
            f"GDPR/MoD PII Redactions: {summary.pii_redactions_count} | "
            f"Wired-Only Interconnects Verified: {summary.wired_only_verified}</text:p>"
        ),
        '      <text:h text:outline-level="2">Chronological Multi-Room Speaker Log</text:h>',
    ]

    for turn in turns:
        t_span = f"[{_format_mm_ss(turn.start_sec)}-{_format_mm_ss(turn.end_sec)}]"
        header = (
            f"{t_span} [{turn.team.value} | {turn.room_name} | Ch-{turn.wired_channel_id:02d}] "
            f"{turn.role_title} ({turn.callsign}) "
            f"(ASR={turn.transcription_confidence:.0%}, Spk={turn.speaker_confidence:.0%})"
        )
        if turn.admin_corrected:
            header += " [ADMIN-VERIFIED]"
        body_line = f"{header}: {turn.normalized_text}"
        lines.append(
            f'      <text:p text:style-name="TranscriptTurn">{escape(body_line)}</text:p>'
        )

    lines.extend(
        [
            "    </office:text>",
            "  </office:body>",
            "</office:document-content>",
        ]
    )
    return "\n".join(lines) + "\n"


def export_session_to_odt(
    summary: WargamingSessionSummary,
    turns: Sequence[DiarizedTranscriptTurn],
    output_path: Path | str,
) -> Path:
    """Write a standards-compliant OASIS ODF 1.3 `.odt` wargaming transcript document."""
    dest = Path(output_path)
    dest.parent.mkdir(parents=True, exist_ok=True)

    manifest_xml = _build_manifest_xml()
    meta_xml = _build_meta_xml(summary)
    styles_xml = _build_styles_xml()
    content_xml = _build_content_xml(summary, turns)

    with zipfile.ZipFile(dest, mode="w", compression=zipfile.ZIP_DEFLATED) as zf:
        # Per OASIS ODF 1.3 Part 2 §3.3, `mimetype` MUST be first and uncompressed!
        mime_info = zipfile.ZipInfo("mimetype")
        mime_info.compress_type = zipfile.ZIP_STORED
        zf.writestr(mime_info, ODT_MIMETYPE.encode("ascii"))
        zf.writestr("META-INF/manifest.xml", manifest_xml.encode("utf-8"))
        zf.writestr("meta.xml", meta_xml.encode("utf-8"))
        zf.writestr("styles.xml", styles_xml.encode("utf-8"))
        zf.writestr("content.xml", content_xml.encode("utf-8"))

    return dest


def inspect_odt_document(odt_path: Path | str) -> dict[str, Any]:
    """Validate an exported `.odt` archive and extract paragraph count & plain text."""
    src = Path(odt_path)
    with zipfile.ZipFile(src, mode="r") as zf:
        names = zf.namelist()
        first_info = zf.infolist()[0]
        mimetype_str = zf.read("mimetype").decode("ascii")
        # Parse XML trees strictly to guarantee well-formed ODF XML
        manifest_root = ET.fromstring(zf.read("META-INF/manifest.xml"))
        content_root = ET.fromstring(zf.read("content.xml"))

    ns = {"text": "urn:oasis:names:tc:opendocument:xmlns:text:1.0"}
    paragraphs = [
        "".join(elem.itertext())
        for elem in content_root.findall(".//text:p", ns)
    ]
    return {
        "valid_odf": (
            names[0] == "mimetype"
            and first_info.compress_type == zipfile.ZIP_STORED
            and mimetype_str == ODT_MIMETYPE
            and "META-INF/manifest.xml" in names
            and "content.xml" in names
        ),
        "first_entry": names[0],
        "mimetype": mimetype_str,
        "manifest_entries": len(list(manifest_root)),
        "paragraph_count": len(paragraphs),
        "plain_text": "\n".join(paragraphs),
    }
