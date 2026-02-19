"""
Skill gap analysis module.

Computes the difference between user skills and required role skills.
"""

from typing import List, Dict, Set


def compute_skill_gap(user_skills: List[str], 
                      required_skills: List[str]) -> Dict[str, List[str]]:
    """
    Compute skill gaps between user and role requirements.
    
    Args:
        user_skills: List of skills the user has
        required_skills: List of skills required for the role
        
    Returns:
        Dictionary with skill gap analysis
    """
    # Convert to sets for set operations (case-insensitive)
    user_skills_set = set(s.lower() for s in user_skills)
    required_skills_set = set(s.lower() for s in required_skills)
    
    # Compute gaps
    missing_skills = sorted(list(required_skills_set - user_skills_set))
    overlap_skills = sorted(list(user_skills_set & required_skills_set))
    extra_skills = sorted(list(user_skills_set - required_skills_set))
    
    return {
        "user_skills": sorted(list(user_skills_set)),
        "required_skills": sorted(list(required_skills_set)),
        "missing_skills": missing_skills,
        "overlap_skills": overlap_skills,
        "extra_skills": extra_skills,
        "coverage_percentage": (len(overlap_skills) / len(required_skills_set) * 100) if required_skills_set else 0,
        "gap_count": len(missing_skills)
    }


def prioritize_skills(gap_analysis: Dict[str, List[str]], 
                     skill_importance: Dict[str, float] = None) -> List[str]:
    """
    Prioritize missing skills for learning.
    
    Args:
        gap_analysis: Result from compute_skill_gap()
        skill_importance: Optional dict mapping skills to importance scores
        
    Returns:
        Prioritized list of missing skills
    """
    missing_skills = gap_analysis.get("missing_skills", [])
    
    if not skill_importance:
        # Default: return as-is (alphabetical)
        return missing_skills
    
    # Sort by importance score
    prioritized = sorted(
        missing_skills,
        key=lambda s: skill_importance.get(s, 0),
        reverse=True
    )
    
    return prioritized


def estimate_learning_effort(missing_skills: List[str]) -> Dict[str, any]:
    """
    Estimate learning effort for missing skills.
    
    Args:
        missing_skills: List of skills to learn
        
    Returns:
        Dictionary with effort estimates
    """
    # Simple effort estimation based on skill complexity
    # In a real system, this would be more sophisticated
    
    high_effort_skills = {
        "machine learning", "deep learning", "reinforcement learning",
        "computer vision", "nlp", "tensorflow", "pytorch", "kubernetes",
        "microservices", "distributed systems"
    }
    
    medium_effort_skills = {
        "python", "java", "javascript", "sql", "docker", "aws", "gcp",
        "react", "django", "flask", "fastapi", "postgresql", "mongodb"
    }
    
    total_effort_hours = 0
    skill_efforts = {}
    
    for skill in missing_skills:
        skill_lower = skill.lower()
        
        if any(h in skill_lower for h in high_effort_skills):
            effort = 40  # hours
            difficulty = "High"
        elif any(m in skill_lower for m in medium_effort_skills):
            effort = 20  # hours
            difficulty = "Medium"
        else:
            effort = 10  # hours
            difficulty = "Low"
        
        skill_efforts[skill] = {
            "estimated_hours": effort,
            "difficulty": difficulty
        }
        total_effort_hours += effort
    
    return {
        "total_estimated_hours": total_effort_hours,
        "skill_efforts": skill_efforts,
        "estimated_weeks": total_effort_hours / 10  # Assuming 10 hours per week
    }
