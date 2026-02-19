"""NLP module for SkillSage."""

from .skill_extraction import (
    extract_skills,
    normalize_skills,
    extract_and_normalize_skills,
    get_skill_vocabulary,
    get_skill_categories
)
from .embeddings import (
    EmbeddingModel,
    cosine_similarity,
    batch_cosine_similarity,
    find_most_similar,
    get_embedding_model,
    encode_texts,
    semantic_similarity
)
from .resume_parser import (
    ResumeParser,
    parse_resume,
    extract_skills_from_resume
)
from .role_processor import (
    RoleProcessor,
    get_role_processor,
    load_and_process_roles
)

__all__ = [
    "extract_skills",
    "normalize_skills",
    "extract_and_normalize_skills",
    "get_skill_vocabulary",
    "get_skill_categories",
    "EmbeddingModel",
    "cosine_similarity",
    "batch_cosine_similarity",
    "find_most_similar",
    "get_embedding_model",
    "encode_texts",
    "semantic_similarity",
    "ResumeParser",
    "parse_resume",
    "extract_skills_from_resume",
    "RoleProcessor",
    "get_role_processor",
    "load_and_process_roles"
]
