"""
Skill graph building module.

Creates a directed graph of skills, courses, and roles with dependencies.
"""

import networkx as nx
from typing import List, Dict, Set, Tuple


class SkillGraph:
    """Graph representing skill dependencies and relationships."""
    
    def __init__(self):
        """Initialize the skill graph."""
        self.graph = nx.DiGraph()
        self._add_skill_prerequisites()
    
    def _add_skill_prerequisites(self):
        """Add prerequisite relationships between skills."""
        # Define skill dependencies (prerequisite -> advanced skill)
        prerequisites = [
            # Programming fundamentals
            ("programming", "python"),
            ("programming", "java"),
            ("programming", "javascript"),
            ("programming", "cpp"),
            
            # Python ecosystem
            ("python", "pandas"),
            ("python", "numpy"),
            ("python", "scikit-learn"),
            ("python", "tensorflow"),
            ("python", "pytorch"),
            
            # Data science path
            ("python", "data science"),
            ("data science", "machine learning"),
            ("statistics", "machine learning"),
            ("linear algebra", "machine learning"),
            
            # Machine learning path
            ("machine learning", "deep learning"),
            ("machine learning", "nlp"),
            ("machine learning", "computer vision"),
            
            # Deep learning specializations
            ("deep learning", "tensorflow"),
            ("deep learning", "pytorch"),
            ("deep learning", "cnn"),
            ("deep learning", "rnn"),
            ("deep learning", "lstm"),
            ("deep learning", "transformer"),
            
            # NLP path
            ("nlp", "bert"),
            ("nlp", "gpt"),
            ("nlp", "spacy"),
            ("nlp", "nltk"),
            
            # Web development path
            ("javascript", "react"),
            ("javascript", "nodejs"),
            ("html", "web development"),
            ("css", "web development"),
            ("javascript", "web development"),
            ("web development", "fastapi"),
            ("web development", "django"),
            ("web development", "express"),
            
            # Database path
            ("sql", "postgresql"),
            ("sql", "mysql"),
            ("sql", "mongodb"),
            
            # DevOps path
            ("linux", "docker"),
            ("docker", "kubernetes"),
            ("docker", "ci/cd"),
            ("kubernetes", "microservices"),
            
            # Cloud path
            ("docker", "aws"),
            ("docker", "gcp"),
            ("docker", "azure"),
            
            # Advanced topics
            ("machine learning", "reinforcement learning"),
            ("algorithms", "machine learning"),
        ]
        
        # Add edges to graph
        for prereq, advanced in prerequisites:
            self.graph.add_edge(prereq, advanced, weight=1)
    
    def add_skill(self, skill: str):
        """
        Add a skill node to the graph.
        
        Args:
            skill: Skill name
        """
        if skill not in self.graph:
            self.graph.add_node(skill, node_type="skill")
    
    def add_prerequisite(self, prereq: str, advanced: str):
        """
        Add a prerequisite relationship.
        
        Args:
            prereq: Prerequisite skill
            advanced: Advanced skill that requires the prerequisite
        """
        self.add_skill(prereq)
        self.add_skill(advanced)
        self.graph.add_edge(prereq, advanced, weight=1)
    
    def add_course_node(self, course_id: str, course_title: str, skills: List[str]):
        """
        Add a course node to the graph.
        
        Args:
            course_id: Unique course identifier
            course_title: Course title
            skills: List of skills taught by the course
        """
        node_id = f"course_{course_id}"
        self.graph.add_node(node_id, node_type="course", title=course_title)
        
        # Connect course to skills it teaches
        for skill in skills:
            self.add_skill(skill)
            self.graph.add_edge(node_id, skill, weight=1, edge_type="teaches")
    
    def add_role_node(self, role_name: str, required_skills: List[str]):
        """
        Add a role node to the graph.
        
        Args:
            role_name: Job role name
            required_skills: List of required skills for the role
        """
        node_id = f"role_{role_name}"
        self.graph.add_node(node_id, node_type="role")
        
        # Connect role to required skills
        for skill in required_skills:
            self.add_skill(skill)
            self.graph.add_edge(node_id, skill, weight=1, edge_type="requires")
    
    def get_skill_prerequisites(self, skill: str) -> List[str]:
        """
        Get all prerequisite skills for a given skill.
        
        Args:
            skill: Skill name
            
        Returns:
            List of prerequisite skills
        """
        if skill not in self.graph:
            return []
        
        # Find all nodes that have a path to this skill
        prerequisites = []
        try:
            for node in self.graph.nodes():
                if node != skill and nx.has_path(self.graph, node, skill):
                    # Check if it's a direct prerequisite
                    if self.graph.has_edge(node, skill):
                        prerequisites.append(node)
        except nx.NetworkXError:
            pass
        
        return prerequisites
    
    def get_dependent_skills(self, skill: str) -> List[str]:
        """
        Get all skills that depend on a given skill.
        
        Args:
            skill: Skill name
            
        Returns:
            List of dependent skills
        """
        if skill not in self.graph:
            return []
        
        # Get all successors (skills that depend on this one)
        return list(self.graph.successors(skill))
    
    def get_all_skills(self) -> List[str]:
        """
        Get all skill nodes in the graph.
        
        Returns:
            List of skill names
        """
        skills = []
        for node in self.graph.nodes():
            node_type = self.graph.nodes[node].get('node_type', 'skill')
            if node_type == 'skill':
                skills.append(node)
        return sorted(skills)
    
    def get_graph_stats(self) -> Dict:
        """
        Get statistics about the graph.
        
        Returns:
            Dictionary with graph statistics
        """
        return {
            "total_nodes": self.graph.number_of_nodes(),
            "total_edges": self.graph.number_of_edges(),
            "skill_nodes": len([n for n in self.graph.nodes() 
                               if self.graph.nodes[n].get('node_type') == 'skill']),
            "course_nodes": len([n for n in self.graph.nodes() 
                                if self.graph.nodes[n].get('node_type') == 'course']),
            "role_nodes": len([n for n in self.graph.nodes() 
                              if self.graph.nodes[n].get('node_type') == 'role'])
        }


# Global skill graph instance
_skill_graph = None


def get_skill_graph() -> SkillGraph:
    """
    Get or create the global skill graph.
    
    Returns:
        SkillGraph instance
    """
    global _skill_graph
    
    if _skill_graph is None:
        _skill_graph = SkillGraph()
    
    return _skill_graph
