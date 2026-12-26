"""Offline BM25 + Faceted Natural-Language Search over Wargaming Transcripts (`a176bba9`)."""

from __future__ import annotations

import math
import re
from collections.abc import Sequence

from .models import DiarizedTranscriptTurn, TranscriptSearchHit, WargameTeam

_WORD_RE = re.compile(r"[A-Za-z0-9_-]{2,}")


def _tokenize(text: str) -> list[str]:
    return [w.lower() for w in _WORD_RE.findall(text)]


class WargamingTranscriptIndex:
    """Instant offline natural-language search index over diarized wargaming turns."""

    def __init__(self, turns: Sequence[DiarizedTranscriptTurn] = ()) -> None:
        self._turns: list[DiarizedTranscriptTurn] = list(turns)

    def add_turns(self, turns: Sequence[DiarizedTranscriptTurn]) -> None:
        self._turns.extend(turns)

    def query(
        self,
        natural_language_query: str,
        *,
        team: WargameTeam | str | None = None,
        room_name: str | None = None,
        min_confidence: float = 0.0,
        limit: int = 10,
    ) -> list[TranscriptSearchHit]:
        """Search turns using BM25 lexical scoring + role/team/room metadata boosting."""
        q_tokens = _tokenize(natural_language_query)
        if not q_tokens or not self._turns:
            return []

        team_filter = (
            (team if isinstance(team, WargameTeam) else WargameTeam(str(team).upper()))
            if team is not None
            else None
        )

        docs_tokens: list[list[str]] = []
        filtered_turns: list[DiarizedTranscriptTurn] = []
        for t in self._turns:
            if team_filter is not None and t.team != team_filter:
                continue
            if room_name is not None and t.room_name != room_name:
                continue
            if t.transcription_confidence < min_confidence:
                continue
            filtered_turns.append(t)
            combined = f"{t.role_title} {t.room_name} {t.team.value} {t.normalized_text}"
            docs_tokens.append(_tokenize(combined))

        if not filtered_turns:
            return []

        n_docs = len(docs_tokens)
        avg_dl = sum(len(d) for d in docs_tokens) / max(n_docs, 1)
        df: dict[str, int] = {}
        for d in docs_tokens:
            for term in set(d):
                df[term] = df.get(term, 0) + 1

        k1 = 1.5
        b = 0.75
        hits: list[TranscriptSearchHit] = []
        for turn, d_toks in zip(filtered_turns, docs_tokens, strict=True):
            dl = len(d_toks)
            tf_map: dict[str, int] = {}
            for tok in d_toks:
                tf_map[tok] = tf_map.get(tok, 0) + 1

            score = 0.0
            for q_term in q_tokens:
                tf = tf_map.get(q_term, 0)
                if tf == 0:
                    continue
                doc_freq = df.get(q_term, 0)
                idf = math.log(1.0 + (n_docs - doc_freq + 0.5) / (doc_freq + 0.5))
                denom = tf + k1 * (1.0 - b + b * (dl / max(avg_dl, 1.0)))
                score += idf * ((tf * (k1 + 1.0)) / max(denom, 1e-9))

            if score > 0.0:
                hits.append(
                    TranscriptSearchHit(
                        turn_id=turn.turn_id,
                        score=round(score, 4),
                        start_sec=turn.start_sec,
                        end_sec=turn.end_sec,
                        role_title=turn.role_title,
                        team=turn.team,
                        room_name=turn.room_name,
                        normalized_text=turn.normalized_text,
                        transcription_confidence=turn.transcription_confidence,
                    )
                )

        hits.sort(key=lambda h: (-h.score, h.start_sec))
        return hits[: max(1, limit)]
