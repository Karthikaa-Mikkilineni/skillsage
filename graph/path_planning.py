"""
Path planning module for generating learning paths.

Uses graph algorithms to find optimal skill learning sequences.
"""

import networkx as nx
from typing import List, Dict, Set, Tuple, Optional
from collections import deque
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from graph.build_graph import SkillGraph


def find_shortest_skill_path(user_skills: List[str], 
                             target_skills: List[str],
                             graph: SkillGraph) -> List[str]:
    """
    Find the shortest path from user skills to target skills.
    
    Uses BFS to find the minimum number of skills to learn.
    
    Args:
        user_skills: Skills the user already has
        target_skills: Skills the user wants to acquire
        graph: SkillGraph instance
        
    Returns:
        Ordered list of skills to learn
    """
    # Normalize skills
    user_skills_set = set(s.lower() for s in user_skills)
    target_skills_set = set(s.lower() for s in target_skills)
    
    # Skills already known
    known_skills = user_skills_set.copy()
    
    # Skills to learn
    missing_skills = target_skills_set - user_skills_set
    
    if not missing_skills:
        return []
    
    # Build learning path using BFS
    learning_path = []
    visited = set(known_skills)
    queue = deque([(skill, [skill]) for skill in known_skills])
    
    while queue:
        current_skill, path = queue.popleft()
        
        # Get skills that depend on current skill
        dependents = graph.get_dependent_skills(current_skill)
        
        for dependent in dependents:
            if dependent not in visited:
                visited.add(dependent)
                new_path = path + [dependent]
                
                # Check if we've reached a target skill
                if dependent in missing_skills:
                    learning_path.append(dependent)
                
                queue.append((dependent, new_path))
    
    # Return unique skills in order
    return list(dict.fromkeys(learning_path))


def topological_sort_skills(skills: List[str], 
                            graph: SkillGraph) -> List[str]:
    """
    Sort skills in topological order (prerequisites before dependents).
    
    Args:
        skills: List of skills to sort
        graph: SkillGraph instance
        
    Returns:
        Topologically sorted list of skills
    """
    # Create subgraph with only the specified skills
    subgraph = graph.graph.subgraph(skills)
    
    try:
        # Get topological sort
        sorted_skills = list(nx.topological_sort(subgraph))
        return sorted_skills
    except nx.NetworkXError:
        # If there's a cycle, just return the skills as-is
        return skills


def compute_learning_sequence(user_skills: List[str],
                             target_skills: List[str],
                             graph: SkillGraph) -> Dict[str, any]:
    """
    Compute a complete learning sequence with prerequisites.
    
    Args:
        user_skills: Skills the user has
        target_skills: Target skills to acquire
        graph: SkillGraph instance
        
    Returns:
        Dictionary with learning plan
    """
    # Normalize
    user_skills_set = set(s.lower() for s in user_skills)
    target_skills_set = set(s.lower() for s in target_skills)
    
    # Find missing skills
    missing_skills = list(target_skills_set - user_skills_set)
    
    if not missing_skills:
        return {
            "user_skills": sorted(list(user_skills_set)),
            "target_skills": sorted(list(target_skills_set)),
            "missing_skills": [],
            "learning_sequence": [],
            "prerequisites_needed": {},
            "total_skills_to_learn": 0
        }
    
    # For each missing skill, find its prerequisites
    prerequisites_needed = {}
    all_skills_to_learn = set(missing_skills)
    
    for skill in missing_skills:
        prereqs = graph.get_skill_prerequisites(skill)
        # Filter to only those not already known
        unknown_prereqs = [p for p in prereqs if p not in user_skills_set]
        if unknown_prereqs:
            prerequisites_needed[skill] = unknown_prereqs
            all_skills_to_learn.update(unknown_prereqs)
    
    # Sort all skills to learn in topological order
    learning_sequence = topological_sort_skills(list(all_skills_to_learn), graph)
    
    return {
        "user_skills": sorted(list(user_skills_set)),
        "target_skills": sorted(list(target_skills_set)),
        "missing_skills": sorted(missing_skills),
        "learning_sequence": learning_sequence,
        "prerequisites_needed": prerequisites_needed,
        "total_skills_to_learn": len(all_skills_to_learn),
        "additional_prerequisites": len(all_skills_to_learn) - len(missing_skills)
    }


def estimate_learning_path_difficulty(learning_sequence: List[str],
                                     graph: SkillGraph) -> Dict[str, any]:
    """
    Estimate difficulty and effort for a learning path.
    
    Args:
        learning_sequence: Ordered list of skills to learn
        graph: SkillGraph instance
        
    Returns:
        Dictionary with difficulty estimates
    """
    # Simple difficulty estimation
    difficulty_scores = {
        "programming": 3,
        "python": 3,
        "java": 4,
        "javascript": 3,
        "cpp": 5,
        "machine learning": 7,
        "deep learning": 8,
        "reinforcement learning": 9,
        "nlp": 8,
        "computer vision": 8,
        "tensorflow": 7,
        "pytorch": 7,
        "kubernetes": 8,
        "microservices": 7,
    }
    
    total_difficulty = 0
    skill_difficulties = {}
    
    for skill in learning_sequence:
        # Get base difficulty
        difficulty = difficulty_scores.get(skill.lower(), 5)
        
        # Adjust based on prerequisites
        prereqs = graph.get_skill_prerequisites(skill)
        if prereqs:
            difficulty += len(prereqs) * 0.5
        
        skill_difficulties[skill] = min(difficulty, 10)
        total_difficulty += difficulty
    
    avg_difficulty = total_difficulty / len(learning_sequence) if learning_sequence else 0
    
    return {
        "skill_difficulties": skill_difficulties,
        "average_difficulty": avg_difficulty,
        "total_difficulty_score": total_difficulty,
        "difficulty_level": "Easy" if avg_difficulty < 4 else "Medium" if avg_difficulty < 7 else "Hard"
    }
