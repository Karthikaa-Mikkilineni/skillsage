"""
Learning path generation module.

Orchestrates the entire pipeline from user input to personalized learning path.
"""

from typing import Dict, List, Optional, Any
import json
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from nlp.skill_extraction import extract_and_normalize_skills
from nlp.resume_parser import parse_resume
from nlp.role_processor import get_role_processor
from courses.course_repository import get_course_repository
from graph.build_graph import get_skill_graph
from graph.path_planning import compute_learning_sequence, estimate_learning_path_difficulty
from recommender.gap_analysis import compute_skill_gap, estimate_learning_effort


def generate_learning_path(
    target_role_text: str,
    free_text_profile: Optional[str] = None,
    resume_path: Optional[str] = None,
    extra_skills: Optional[List[str]] = None,
    role_processor=None,
    course_repository=None,
    skill_graph=None
) -> Dict[str, Any]:
    """
    Generate a personalized learning path for a user.
    
    Args:
        target_role_text: Target job role (e.g., "Machine Learning Engineer")
        free_text_profile: Optional free-text description of user background
        resume_path: Optional path to resume file
        extra_skills: Optional list of additional skills to include
        role_processor: Optional RoleProcessor instance
        course_repository: Optional CourseRepository instance
        skill_graph: Optional SkillGraph instance
        
    Returns:
        Dictionary with complete learning path recommendation
    """
    
    # Initialize components if not provided
    if role_processor is None:
        role_processor = get_role_processor()
    if course_repository is None:
        course_repository = get_course_repository()
    if skill_graph is None:
        skill_graph = get_skill_graph()
    
    # Step 1: Extract user skills from all sources
    user_skills = []
    
    # From resume
    if resume_path:
        try:
            resume_data = parse_resume(resume_path)
            user_skills.extend(resume_data.get("extracted_skills", []))
        except Exception as e:
            print(f"Warning: Could not parse resume: {e}")
    
    # From free text profile
    if free_text_profile:
        profile_skills = extract_and_normalize_skills(free_text_profile)
        user_skills.extend(profile_skills)
        print(f"[DEBUG] Skills from background text: {profile_skills}")
    
    # From extra skills (normalize them too)
    if extra_skills:
        from nlp.skill_extraction import normalize_skills
        normalized_extra = normalize_skills(extra_skills)
        user_skills.extend(normalized_extra)
        print(f"[DEBUG] Skills from input field: {normalized_extra}")
    
    # Deduplicate and normalize
    user_skills = list(set(s.lower() for s in user_skills))
    print(f"[DEBUG] All user skills: {user_skills}")
    
    # Step 2: Find closest matching role
    matched_role, role_similarity = role_processor.find_closest_role(target_role_text)
    
    if not matched_role:
        return {
            "status": "error",
            "message": f"Could not find a matching role for '{target_role_text}'",
            "input_target_role": target_role_text
        }
    
    # Step 3: Get required skills for the matched role
    required_skills = role_processor.get_role_skills(matched_role)
    
    # Step 4: Compute skill gap
    gap_analysis = compute_skill_gap(user_skills, required_skills)
    
    # Step 5: Generate learning sequence
    learning_sequence_info = compute_learning_sequence(
        user_skills,
        required_skills,
        skill_graph
    )
    
    learning_sequence = learning_sequence_info["learning_sequence"]
    
    # Step 6: Estimate learning effort
    effort_estimate = estimate_learning_effort(gap_analysis["missing_skills"])
    
    # Step 7: Estimate path difficulty
    difficulty_estimate = estimate_learning_path_difficulty(learning_sequence, skill_graph)
    
    # Step 8: Recommend courses for each missing skill
    courses_path = []
    
    for skill in gap_analysis["missing_skills"]:
        try:
            ranked_courses = course_repository.rank_courses_for_skill(skill, top_k=3)
            
            for course in ranked_courses[:2]:  # Top 2 courses per skill
                courses_path.append({
                    "skill": skill,
                    "course_id": course["course_id"],
                    "title": course["title"],
                    "provider": course["provider"],
                    "url": course["url"],
                    "rating": course["rating"],
                    "level": course["level"],
                    "duration": course["duration"],
                    "relevance_score": course["relevance_score"],
                    "reason": f"Teaches {skill} with {course['relevance_score']:.1%} relevance"
                })
        except Exception as e:
            print(f"Warning: Could not find courses for {skill}: {e}")
    
    # Step 9: Generate natural language explanation
    explanation = _generate_explanation(
        target_role_text,
        matched_role,
        role_similarity,
        user_skills,
        gap_analysis,
        effort_estimate,
        difficulty_estimate
    )
    
    # Step 10: Compile final response
    return {
        "status": "success",
        "input_target_role": target_role_text,
        "matched_role": matched_role,
        "role_match_confidence": float(role_similarity),
        "user_skills": sorted(gap_analysis["user_skills"]),
        "required_skills": sorted(gap_analysis["required_skills"]),
        "missing_skills": gap_analysis["missing_skills"],
        "overlap_skills": gap_analysis["overlap_skills"],
        "coverage_percentage": gap_analysis["coverage_percentage"],
        "skills_path": learning_sequence,
        "courses_path": courses_path,
        "learning_effort": {
            "total_estimated_hours": effort_estimate["total_estimated_hours"],
            "estimated_weeks": effort_estimate["estimated_weeks"],
            "skill_efforts": effort_estimate["skill_efforts"]
        },
        "path_difficulty": {
            "difficulty_level": difficulty_estimate["difficulty_level"],
            "average_difficulty": difficulty_estimate["average_difficulty"],
            "skill_difficulties": difficulty_estimate["skill_difficulties"]
        },
        "explanation": explanation
    }


def _generate_explanation(
    target_role: str,
    matched_role: str,
    confidence: float,
    user_skills: List[str],
    gap_analysis: Dict,
    effort_estimate: Dict,
    difficulty_estimate: Dict
) -> str:
    """
    Generate a natural language explanation of the learning path.
    
    Args:
        target_role: User's target role
        matched_role: Matched role from database
        confidence: Confidence score of the match
        user_skills: User's current skills
        gap_analysis: Gap analysis results
        effort_estimate: Learning effort estimates
        difficulty_estimate: Difficulty estimates
        
    Returns:
        Natural language explanation
    """
    
    lines = []
    
    # Introduction
    lines.append(f"SkillSage Learning Path Recommendation")
    lines.append("=" * 50)
    
    # Role matching
    lines.append(f"\nTarget Role: {target_role}")
    lines.append(f"Matched Role: {matched_role}")
    lines.append(f"Match Confidence: {confidence:.1%}")
    
    # Current status
    lines.append(f"\n[Status] Current Status:")
    lines.append(f"  - You have {len(user_skills)} skills")
    lines.append(f"  - Role requires {len(gap_analysis['required_skills'])} skills")
    lines.append(f"  - You already have {len(gap_analysis['overlap_skills'])} required skills ({gap_analysis['coverage_percentage']:.1f}%)")
    
    # Skills to learn
    missing_count = len(gap_analysis["missing_skills"])
    if missing_count > 0:
        lines.append(f"\n[Skills] Skills to Learn ({missing_count}):")
        for skill in gap_analysis["missing_skills"][:5]:
            lines.append(f"  - {skill}")
        if missing_count > 5:
            lines.append(f"  - ... and {missing_count - 5} more")
    else:
        lines.append(f"\n[OK] You already have all required skills!")
    
    # Learning effort
    lines.append(f"\n[Effort] Learning Effort:")
    lines.append(f"  - Estimated total: {effort_estimate['total_estimated_hours']} hours")
    lines.append(f"  - Estimated duration: {effort_estimate['estimated_weeks']:.1f} weeks (at 10 hrs/week)")
    lines.append(f"  - Difficulty level: {difficulty_estimate['difficulty_level']}")
    
    # Recommendations
    lines.append(f"\n[Recommendations]:")
    lines.append(f"  1. Start with foundational skills (Python, Statistics, etc.)")
    lines.append(f"  2. Progress through intermediate skills (ML frameworks, etc.)")
    lines.append(f"  3. Build projects to apply your knowledge")
    lines.append(f"  4. Review and practice regularly")
    
    lines.append(f"\n[Next Steps]:")
    lines.append(f"  - Review the recommended courses below")
    lines.append(f"  - Start with courses marked as 'Beginner' level")
    lines.append(f"  - Build a portfolio project as you learn")
    
    return "\n".join(lines)
