"""API module for SkillSage."""

from .main import app
from .schemas import (
    RecommendPathRequest,
    LearningPathResponse,
    SkillExtractionRequest,
    SkillExtractionResponse,
    GapAnalysisRequest,
    GapAnalysisResponse,
    RolesListResponse,
    ErrorResponse
)

__all__ = [
    "app",
    "RecommendPathRequest",
    "LearningPathResponse",
    "SkillExtractionRequest",
    "SkillExtractionResponse",
    "GapAnalysisRequest",
    "GapAnalysisResponse",
    "RolesListResponse",
    "ErrorResponse"
]
