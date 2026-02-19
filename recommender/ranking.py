"""
Course ranking module.

Provides ranking and scoring functions for courses based on relevance and quality.
"""

from typing import List, Dict, Tuple
import numpy as np


def compute_course_score(
    course: Dict,
    skill_relevance: float = 1.0,
    rating_weight: float = 0.3,
    level_preference: str = "Intermediate"
) -> float:
    """
    Compute a composite score for a course.
    
    Args:
        course: Course dictionary with relevance_score, rating, level
        skill_relevance: Weight for skill relevance (0-1)
        rating_weight: Weight for course rating (0-1)
        level_preference: Preferred difficulty level
        
    Returns:
        Composite score (0-1)
    """
    score = 0.0
    
    # Skill relevance component
    relevance = course.get("relevance_score", 0.5)
    score += relevance * skill_relevance
    
    # Rating component
    rating = course.get("rating", 0.0)
    if rating:
        normalized_rating = rating / 5.0  # Normalize to 0-1
        score += normalized_rating * rating_weight
    
    # Level preference component
    level = course.get("level", "").lower()
    level_pref = level_preference.lower()
    
    if level == level_pref:
        score += 0.1
    elif level in ["beginner", "intermediate", "advanced"]:
        # Slight boost for any valid level
        score += 0.05
    
    # Normalize to 0-1
    return min(score, 1.0)


def rank_courses(
    courses: List[Dict],
    skill_relevance_weight: float = 0.6,
    rating_weight: float = 0.3,
    level_preference: str = "Intermediate"
) -> List[Tuple[Dict, float]]:
    """
    Rank courses by composite score.
    
    Args:
        courses: List of course dictionaries
        skill_relevance_weight: Weight for skill relevance
        rating_weight: Weight for rating
        level_preference: Preferred difficulty level
        
    Returns:
        List of (course, score) tuples, sorted by score descending
    """
    scored_courses = []
    
    for course in courses:
        score = compute_course_score(
            course,
            skill_relevance=skill_relevance_weight,
            rating_weight=rating_weight,
            level_preference=level_preference
        )
        scored_courses.append((course, score))
    
    # Sort by score descending
    scored_courses.sort(key=lambda x: x[1], reverse=True)
    
    return scored_courses


def diversify_course_recommendations(
    courses: List[Dict],
    top_k: int = 5,
    max_per_provider: int = 2
) -> List[Dict]:
    """
    Select diverse course recommendations (avoid too many from same provider).
    
    Args:
        courses: List of ranked courses
        top_k: Number of courses to return
        max_per_provider: Maximum courses from same provider
        
    Returns:
        Diversified list of top courses
    """
    selected = []
    provider_counts = {}
    
    for course in courses:
        if len(selected) >= top_k:
            break
        
        provider = course.get("provider", "Unknown")
        count = provider_counts.get(provider, 0)
        
        if count < max_per_provider:
            selected.append(course)
            provider_counts[provider] = count + 1
    
    return selected


def compute_ndcg_at_k(
    ranked_courses: List[Dict],
    relevant_courses: List[str],
    k: int = 5
) -> float:
    """
    Compute Normalized Discounted Cumulative Gain @ k.
    
    Args:
        ranked_courses: List of ranked courses
        relevant_courses: List of course IDs that are relevant
        k: Cutoff for evaluation
        
    Returns:
        NDCG@k score (0-1)
    """
    # Compute DCG
    dcg = 0.0
    for i, course in enumerate(ranked_courses[:k]):
        course_id = course.get("course_id", "")
        relevance = 1.0 if course_id in relevant_courses else 0.0
        
        # DCG formula: rel_i / log2(i+2)
        dcg += relevance / np.log2(i + 2)
    
    # Compute IDCG (ideal DCG)
    idcg = 0.0
    for i in range(min(k, len(relevant_courses))):
        idcg += 1.0 / np.log2(i + 2)
    
    # Compute NDCG
    if idcg == 0:
        return 0.0
    
    return dcg / idcg


def compute_mrr(
    ranked_courses: List[Dict],
    relevant_courses: List[str]
) -> float:
    """
    Compute Mean Reciprocal Rank.
    
    Args:
        ranked_courses: List of ranked courses
        relevant_courses: List of course IDs that are relevant
        
    Returns:
        MRR score (0-1)
    """
    for i, course in enumerate(ranked_courses):
        course_id = course.get("course_id", "")
        if course_id in relevant_courses:
            return 1.0 / (i + 1)
    
    return 0.0


def compute_precision_at_k(
    ranked_courses: List[Dict],
    relevant_courses: List[str],
    k: int = 5
) -> float:
    """
    Compute Precision @ k.
    
    Args:
        ranked_courses: List of ranked courses
        relevant_courses: List of course IDs that are relevant
        k: Cutoff for evaluation
        
    Returns:
        Precision@k score (0-1)
    """
    if k == 0:
        return 0.0
    
    relevant_count = 0
    for course in ranked_courses[:k]:
        course_id = course.get("course_id", "")
        if course_id in relevant_courses:
            relevant_count += 1
    
    return relevant_count / k


def compute_recall_at_k(
    ranked_courses: List[Dict],
    relevant_courses: List[str],
    k: int = 5
) -> float:
    """
    Compute Recall @ k.
    
    Args:
        ranked_courses: List of ranked courses
        relevant_courses: List of course IDs that are relevant
        k: Cutoff for evaluation
        
    Returns:
        Recall@k score (0-1)
    """
    if len(relevant_courses) == 0:
        return 0.0
    
    relevant_count = 0
    for course in ranked_courses[:k]:
        course_id = course.get("course_id", "")
        if course_id in relevant_courses:
            relevant_count += 1
    
    return relevant_count / len(relevant_courses)
