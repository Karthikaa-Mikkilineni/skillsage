"""
Pydantic schemas for API requests and responses.
"""

from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field


class RecommendPathRequest(BaseModel):
    """Request schema for learning path recommendation."""
    
    target_role: str = Field(..., description="Target job role")
    free_text_profile: Optional[str] = Field(None, description="Free-text background description")
    resume_path: Optional[str] = Field(None, description="Path to resume file (local)")
    extra_skills: Optional[List[str]] = Field(None, description="Additional skills to include")
    
    class Config:
        schema_extra = {
            "example": {
                "target_role": "Machine Learning Engineer",
                "free_text_profile": "I have 2 years of Python experience and basic statistics knowledge",
                "extra_skills": ["Python", "SQL"]
            }
        }


class CourseRecommendation(BaseModel):
    """Schema for a course recommendation."""
    
    skill: str
    course_id: str
    title: str
    provider: Optional[str]
    url: Optional[str]
    rating: Optional[float]
    level: Optional[str]
    duration: Optional[str]
    relevance_score: float
    reason: str


class LearningPathResponse(BaseModel):
    """Response schema for learning path recommendation."""
    
    status: str
    input_target_role: str
    matched_role: str
    role_match_confidence: float
    user_skills: List[str]
    required_skills: List[str]
    missing_skills: List[str]
    overlap_skills: List[str]
    coverage_percentage: float
    skills_path: List[str]
    courses_path: List[CourseRecommendation]
    learning_effort: Dict[str, Any]
    path_difficulty: Dict[str, Any]
    explanation: str


class SkillExtractionRequest(BaseModel):
    """Request schema for skill extraction."""
    
    text: str = Field(..., description="Text to extract skills from")
    
    class Config:
        schema_extra = {
            "example": {
                "text": "I have 5 years of Python programming experience and expertise in TensorFlow and PyTorch"
            }
        }


class SkillExtractionResponse(BaseModel):
    """Response schema for skill extraction."""
    
    skills: List[str]
    count: int


class GapAnalysisRequest(BaseModel):
    """Request schema for gap analysis."""
    
    user_skills: List[str] = Field(..., description="User's current skills")
    role_name: str = Field(..., description="Target role name")
    
    class Config:
        schema_extra = {
            "example": {
                "user_skills": ["Python", "SQL", "Pandas"],
                "role_name": "Machine Learning Engineer"
            }
        }


class GapAnalysisResponse(BaseModel):
    """Response schema for gap analysis."""
    
    user_skills: List[str]
    required_skills: List[str]
    missing_skills: List[str]
    overlap_skills: List[str]
    coverage_percentage: float
    gap_count: int


class RoleInfo(BaseModel):
    """Schema for job role information."""
    
    title: str
    description: str
    required_skills: List[str]
    num_skills: int


class RolesListResponse(BaseModel):
    """Response schema for roles list."""
    
    roles: List[str]
    total_roles: int


class ErrorResponse(BaseModel):
    """Schema for error responses."""
    
    status: str = "error"
    message: str
    details: Optional[Dict[str, Any]] = None
