"""
FastAPI application for SkillSage.

Provides REST API endpoints for learning path recommendations.
"""

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional, List
import logging
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from api.schemas import (
    RecommendPathRequest, LearningPathResponse,
    SkillExtractionRequest, SkillExtractionResponse,
    GapAnalysisRequest, GapAnalysisResponse,
    RolesListResponse, ErrorResponse
)
from recommender.learning_path import generate_learning_path
from nlp.skill_extraction import extract_and_normalize_skills
from nlp.role_processor import get_role_processor
from recommender.gap_analysis import compute_skill_gap
from courses.course_repository import get_course_repository


# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title="SkillSage API",
    description="Personalized STEM Learning Path Recommender",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Global state for lazy loading
_role_processor = None
_course_repository = None


def get_role_processor_instance():
    """Get or initialize role processor."""
    global _role_processor
    if _role_processor is None:
        try:
            _role_processor = get_role_processor()
        except Exception as e:
            logger.error(f"Failed to load role processor: {e}")
    return _role_processor


def get_course_repository_instance():
    """Get or initialize course repository."""
    global _course_repository
    if _course_repository is None:
        try:
            _course_repository = get_course_repository()
        except Exception as e:
            logger.error(f"Failed to load course repository: {e}")
    return _course_repository


@app.get("/", tags=["Health"])
async def root():
    """Root endpoint."""
    return {
        "name": "SkillSage API",
        "version": "1.0.0",
        "description": "Personalized STEM Learning Path Recommender"
    }


@app.get("/health", tags=["Health"])
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


@app.post(
    "/recommend_path",
    response_model=LearningPathResponse,
    tags=["Recommendations"],
    summary="Generate personalized learning path"
)
async def recommend_learning_path(request: RecommendPathRequest):
    """
    Generate a personalized learning path for a user.
    
    - **target_role**: Target job role (required)
    - **free_text_profile**: Optional background description
    - **resume_path**: Optional path to resume file
    - **extra_skills**: Optional list of additional skills
    """
    try:
        logger.info(f"Generating learning path for: {request.target_role}")
        
        result = generate_learning_path(
            target_role_text=request.target_role,
            free_text_profile=request.free_text_profile,
            resume_path=request.resume_path,
            extra_skills=request.extra_skills,
            role_processor=get_role_processor_instance(),
            course_repository=get_course_repository_instance()
        )
        
        if result.get("status") == "error":
            raise HTTPException(status_code=400, detail=result.get("message"))
        
        return result
    
    except Exception as e:
        logger.error(f"Error generating learning path: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post(
    "/extract_skills",
    response_model=SkillExtractionResponse,
    tags=["Skills"],
    summary="Extract skills from text"
)
async def extract_skills(request: SkillExtractionRequest):
    """
    Extract and normalize skills from text.
    
    - **text**: Text to extract skills from
    """
    try:
        logger.info("Extracting skills from text")
        
        skills = extract_and_normalize_skills(request.text)
        
        return {
            "skills": skills,
            "count": len(skills)
        }
    
    except Exception as e:
        logger.error(f"Error extracting skills: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post(
    "/gap_analysis",
    response_model=GapAnalysisResponse,
    tags=["Analysis"],
    summary="Analyze skill gaps"
)
async def analyze_gap(request: GapAnalysisRequest):
    """
    Analyze skill gaps between user and role requirements.
    
    - **user_skills**: User's current skills
    - **role_name**: Target role name
    """
    try:
        logger.info(f"Analyzing gap for role: {request.role_name}")
        
        # Get role processor
        processor = get_role_processor_instance()
        if not processor:
            raise HTTPException(status_code=500, detail="Role processor not initialized")
        
        # Get required skills for role
        try:
            required_skills = processor.get_role_skills(request.role_name)
        except ValueError:
            raise HTTPException(status_code=404, detail=f"Role not found: {request.role_name}")
        
        # Compute gap
        gap = compute_skill_gap(request.user_skills, required_skills)
        
        return gap
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error analyzing gap: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get(
    "/roles",
    response_model=RolesListResponse,
    tags=["Roles"],
    summary="Get list of available roles"
)
async def get_roles():
    """Get list of all available job roles."""
    try:
        logger.info("Fetching roles list")
        
        processor = get_role_processor_instance()
        if not processor:
            raise HTTPException(status_code=500, detail="Role processor not initialized")
        
        roles = processor.get_all_roles()
        
        return {
            "roles": roles,
            "total_roles": len(roles)
        }
    
    except Exception as e:
        logger.error(f"Error fetching roles: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get(
    "/roles/{role_name}",
    tags=["Roles"],
    summary="Get role information"
)
async def get_role_info(role_name: str):
    """Get detailed information about a specific role."""
    try:
        logger.info(f"Fetching info for role: {role_name}")
        
        processor = get_role_processor_instance()
        if not processor:
            raise HTTPException(status_code=500, detail="Role processor not initialized")
        
        try:
            info = processor.get_role_info(role_name)
            return info
        except ValueError:
            raise HTTPException(status_code=404, detail=f"Role not found: {role_name}")
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error fetching role info: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get(
    "/courses/search",
    tags=["Courses"],
    summary="Search courses by skill"
)
async def search_courses(skill: str, top_k: int = 10):
    """
    Search for courses teaching a specific skill.
    
    - **skill**: Skill to search for
    - **top_k**: Number of results to return (default: 10)
    """
    try:
        logger.info(f"Searching courses for skill: {skill}")
        
        repo = get_course_repository_instance()
        if not repo:
            raise HTTPException(status_code=500, detail="Course repository not initialized")
        
        courses = repo.rank_courses_for_skill(skill, top_k=top_k)
        
        return {
            "skill": skill,
            "courses": courses,
            "count": len(courses)
        }
    
    except Exception as e:
        logger.error(f"Error searching courses: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get(
    "/stats",
    tags=["Statistics"],
    summary="Get system statistics"
)
async def get_statistics():
    """Get statistics about available roles and courses."""
    try:
        logger.info("Fetching system statistics")
        
        processor = get_role_processor_instance()
        repo = get_course_repository_instance()
        
        stats = {
            "roles": {
                "total": len(processor.get_all_roles()) if processor else 0
            },
            "courses": repo.get_statistics() if repo else {}
        }
        
        return stats
    
    except Exception as e:
        logger.error(f"Error fetching statistics: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    """Custom HTTP exception handler."""
    return {
        "status": "error",
        "message": exc.detail
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
