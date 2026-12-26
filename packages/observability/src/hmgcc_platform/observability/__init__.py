"""Shared HMGCC observability package (Langfuse v4, Logfire OTel, MLflow & dataset provenance)."""
from __future__ import annotations

import logging
from typing import Any

from . import env_config
from .dataset_provenance import (
    VAULT_PATH_MARKERS,
    DatasetVersionSpec,
    SensitivityTier,
    assert_cloud_eval_allowed,
    build_dataset_eval_tags,
    compute_field_provenance_hash,
    is_vault_uri,
)
from .langfuse_multimodal import (
    LangfuseMediaRef,
    build_experiment_config,
    build_langfuse_media_token,
    verify_in_memory_experiment_summary,
)
from .mlflow_logged_model import (
    FORBIDDEN_SERIALIZATION_FORMATS,
    PICKLE_FREE_FORMATS,
    LoggedModelSpec,
    build_logged_model_uri,
    build_presigned_s3_env,
    score_asymmetric_counterfeit_f1,
    score_bundle_completeness,
    score_cer_wer,
    validate_pickle_free_format,
)


def init_observability() -> bool:
    return False


def init_all_observability() -> dict[str, bool]:
    return {"datadog": False, "mlflow": False, "langfuse": False, "logfire": False}


def is_initialized() -> bool:
    return False


def is_llmobs_enabled() -> bool:
    return False


def get_tracer() -> Any:
    return None


def get_langfuse_client() -> Any:
    return None


def get_logger(name: str | None = None) -> logging.Logger:
    return logging.getLogger(name or __name__)


__all__ = [
    "FORBIDDEN_SERIALIZATION_FORMATS",
    "PICKLE_FREE_FORMATS",
    "VAULT_PATH_MARKERS",
    "DatasetVersionSpec",
    "LangfuseMediaRef",
    "LoggedModelSpec",
    "SensitivityTier",
    "assert_cloud_eval_allowed",
    "build_dataset_eval_tags",
    "build_experiment_config",
    "build_langfuse_media_token",
    "build_logged_model_uri",
    "build_presigned_s3_env",
    "compute_field_provenance_hash",
    "env_config",
    "get_langfuse_client",
    "get_logger",
    "get_tracer",
    "init_all_observability",
    "init_observability",
    "is_initialized",
    "is_llmobs_enabled",
    "is_vault_uri",
    "score_asymmetric_counterfeit_f1",
    "score_bundle_completeness",
    "score_cer_wer",
    "validate_pickle_free_format",
    "verify_in_memory_experiment_summary",
]
