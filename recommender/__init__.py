"""Recommender module for SkillSage."""

from .gap_analysis import (
    compute_skill_gap,
    prioritize_skills,
    estimate_learning_effort
)
from .ranking import (
    compute_course_score,
    rank_courses,
    diversify_course_recommendations,
    compute_ndcg_at_k,
    compute_mrr,
    compute_precision_at_k,
    compute_recall_at_k
)
from .learning_path import (
    generate_learning_path
)

__all__ = [
    "compute_skill_gap",
    "prioritize_skills",
    "estimate_learning_effort",
    "compute_course_score",
    "rank_courses",
    "diversify_course_recommendations",
    "compute_ndcg_at_k",
    "compute_mrr",
    "compute_precision_at_k",
    "compute_recall_at_k",
    "generate_learning_path"
]
