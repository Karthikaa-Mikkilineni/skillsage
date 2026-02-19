"""
Role processor module for building job role taxonomy.

Loads job titles and descriptions, extracts required skills, and provides role matching.
"""

import csv
import numpy as np
from typing import Dict, List, Tuple, Optional
from pathlib import Path
import sys

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from nlp.skill_extraction import extract_and_normalize_skills
from nlp.embeddings import encode_texts, find_most_similar, EmbeddingModel


class RoleProcessor:
    """Processor for job roles and taxonomy building."""
    
    def __init__(self, embedding_model: Optional[EmbeddingModel] = None):
        """
        Initialize the role processor.
        
        Args:
            embedding_model: Optional EmbeddingModel instance
        """
        self.roles = {}
        self.role_embeddings = None
        self.role_names = []
        self.embedding_model = embedding_model
    
    def load_job_roles(self, csv_path: str) -> Dict[str, Dict]:
        """
        Load job roles from CSV file.
        
        Args:
            csv_path: Path to job_title_des.csv
            
        Returns:
            Dictionary of loaded roles
        """
        self.roles = {}
        
        if not Path(csv_path).exists():
            raise FileNotFoundError(f"Job roles CSV not found: {csv_path}")
        
        with open(csv_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if 'job_title' not in row or 'job_description' not in row:
                    raise ValueError("CSV must have 'job_title' and 'job_description' columns")
                
                job_title = row['job_title'].strip()
                job_desc = row['job_description'].strip()
                
                # Extract skills from job description
                required_skills = extract_and_normalize_skills(job_desc)
                
                self.roles[job_title] = {
                    "raw_title": job_title,
                    "description": job_desc,
                    "required_skills": required_skills,
                    "embedding": None
                }
        
        self.role_names = sorted(list(self.roles.keys()))
        return self.roles
    
    def build_embeddings(self) -> np.ndarray:
        """
        Build embeddings for all job roles.
        
        Uses job titles and descriptions for embedding.
        
        Returns:
            Numpy array of role embeddings
        """
        if not self.roles:
            raise ValueError("No roles loaded. Call load_job_roles() first.")
        
        # Prepare texts for embedding (title + description)
        texts = []
        for role_name in self.role_names:
            role = self.roles[role_name]
            # Combine title and description for richer embedding
            text = f"{role['raw_title']} {role['description']}"
            texts.append(text)
        
        # Encode texts
        embeddings = encode_texts(texts)
        
        # Store embeddings
        for i, role_name in enumerate(self.role_names):
            self.roles[role_name]["embedding"] = embeddings[i]
        
        self.role_embeddings = embeddings
        return embeddings
    
    def find_closest_role(self, user_input: str, 
                         threshold: float = 0.3) -> Tuple[Optional[str], float]:
        """
        Find the closest job role to user input.
        
        Args:
            user_input: User's target role description
            threshold: Minimum similarity score (0-1)
            
        Returns:
            Tuple of (role_name, similarity_score) or (None, 0.0) if no match
        """
        if not self.roles:
            raise ValueError("No roles loaded. Call load_job_roles() first.")
        
        if self.role_embeddings is None:
            self.build_embeddings()
        
        # Encode user input
        user_embedding = encode_texts(user_input)
        
        # Find most similar role
        results = find_most_similar(user_embedding[0], self.role_embeddings, top_k=1)
        
        if results:
            idx, similarity = results[0]
            role_name = self.role_names[idx]
            
            if similarity >= threshold:
                return role_name, similarity
        
        return None, 0.0
    
    def get_role_skills(self, role_name: str) -> List[str]:
        """
        Get required skills for a specific role.
        
        Args:
            role_name: Name of the job role
            
        Returns:
            List of required skills
        """
        if role_name not in self.roles:
            raise ValueError(f"Role not found: {role_name}")
        
        return self.roles[role_name]["required_skills"]
    
    def get_all_roles(self) -> List[str]:
        """
        Get list of all available roles.
        
        Returns:
            Sorted list of role names
        """
        return self.role_names.copy()
    
    def get_role_info(self, role_name: str) -> Dict:
        """
        Get complete information about a role.
        
        Args:
            role_name: Name of the job role
            
        Returns:
            Dictionary with role information
        """
        if role_name not in self.roles:
            raise ValueError(f"Role not found: {role_name}")
        
        role = self.roles[role_name]
        return {
            "title": role["raw_title"],
            "description": role["description"],
            "required_skills": role["required_skills"],
            "num_skills": len(role["required_skills"])
        }
    
    def find_similar_roles(self, role_name: str, top_k: int = 5) -> List[Tuple[str, float]]:
        """
        Find roles similar to a given role.
        
        Args:
            role_name: Name of the reference role
            top_k: Number of similar roles to return
            
        Returns:
            List of (role_name, similarity_score) tuples
        """
        if role_name not in self.roles:
            raise ValueError(f"Role not found: {role_name}")
        
        if self.role_embeddings is None:
            self.build_embeddings()
        
        # Get embedding for the reference role
        role_idx = self.role_names.index(role_name)
        role_embedding = self.role_embeddings[role_idx]
        
        # Find similar roles
        results = find_most_similar(role_embedding, self.role_embeddings, top_k=top_k+1)
        
        # Filter out the role itself
        similar_roles = []
        for idx, similarity in results:
            if self.role_names[idx] != role_name:
                similar_roles.append((self.role_names[idx], similarity))
        
        return similar_roles[:top_k]


# Global role processor instance
_role_processor = None


def get_role_processor(csv_path: Optional[str] = None) -> RoleProcessor:
    """
    Get or create the global role processor.
    
    Args:
        csv_path: Path to job_title_des.csv (only needed on first call)
        
    Returns:
        RoleProcessor instance
    """
    global _role_processor
    
    if _role_processor is None:
        _role_processor = RoleProcessor()
        if csv_path:
            _role_processor.load_job_roles(csv_path)
            _role_processor.build_embeddings()
    
    return _role_processor


def load_and_process_roles(csv_path: str) -> RoleProcessor:
    """
    Load and process job roles from CSV.
    
    Args:
        csv_path: Path to job_title_des.csv
        
    Returns:
        Initialized RoleProcessor instance
    """
    processor = RoleProcessor()
    processor.load_job_roles(csv_path)
    processor.build_embeddings()
    return processor
