"""HMGCC domain CocoIndex 1.4 flows (`cocoindex_flows.hmgcc`)."""
from __future__ import annotations

from .flows import (
    HMGCC_CHALLENGES_FLOW_SPEC,
    HMGCC_DEFENCE_CYBER_OSINT_FLOW_SPEC,
    HMGCC_FLOW_SPEC,
    HMGCC_HARDWARE_FORENSICS_FLOW_SPEC,
    HMGCC_RESEARCH_CORPUS_FLOW_SPEC,
    HmgccCorpusChunkRow,
    hmgcc_app,
    hmgcc_challenges_app,
    hmgcc_defence_cyber_osint_app,
    hmgcc_hardware_forensics_app,
    hmgcc_research_corpus_app,
    prepare_hmgcc_indexable_records,
)

__all__ = [
    "HMGCC_CHALLENGES_FLOW_SPEC",
    "HMGCC_DEFENCE_CYBER_OSINT_FLOW_SPEC",
    "HMGCC_FLOW_SPEC",
    "HMGCC_HARDWARE_FORENSICS_FLOW_SPEC",
    "HMGCC_RESEARCH_CORPUS_FLOW_SPEC",
    "HmgccCorpusChunkRow",
    "hmgcc_app",
    "hmgcc_challenges_app",
    "hmgcc_defence_cyber_osint_app",
    "hmgcc_hardware_forensics_app",
    "hmgcc_research_corpus_app",
    "prepare_hmgcc_indexable_records",
]
