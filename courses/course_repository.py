"""
Course repository module for loading and searching courses.

Provides functions to load courses from CSV and rank them by relevance.
"""

import csv
import numpy as np
from typing import List, Dict, Tuple, Optional
from pathlib import Path
from dataclasses import dataclass
import sys

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from nlp.embeddings import encode_texts, find_most_similar


@dataclass
class Course:
    """Data class representing a course."""
    course_id: str
    title: str
    description: str
    skills: List[str]
    rating: Optional[float]
    level: Optional[str]
    subject: Optional[str]
    provider: Optional[str]
    url: Optional[str]
    duration: Optional[str]
    organization: Optional[str]
    instructor: Optional[str]
    
    def to_dict(self) -> Dict:
        """Convert course to dictionary."""
        return {
            "course_id": self.course_id,
            "title": self.title,
            "description": self.description,
            "skills": self.skills,
            "rating": self.rating,
            "level": self.level,
            "subject": self.subject,
            "provider": self.provider,
            "url": self.url,
            "duration": self.duration,
            "organization": self.organization,
            "instructor": self.instructor
        }


class CourseRepository:
    """Repository for managing course data."""
    
    def __init__(self):
        """Initialize the course repository."""
        self.courses = []
        self.course_embeddings = None
        self.course_descriptions = []
    
    def load_from_csv(self, csv_path: str) -> List[Course]:
        """
        Load courses from normalized CSV file.
        
        Args:
            csv_path: Path to courses_normalized.csv
            
        Returns:
            List of Course objects
        """
        if not Path(csv_path).exists():
            raise FileNotFoundError(f"Courses CSV not found: {csv_path}")
        
        self.courses = []
        self.course_descriptions = []
        
        with open(csv_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    # Parse skills
                    skills_str = row.get('skills', '')
                    skills = [s.strip() for s in skills_str.split('|')] if skills_str else []
                    
                    # Parse rating
                    rating = None
                    if row.get('rating'):
                        try:
                            rating = float(row['rating'])
                        except ValueError:
                            pass
                    
                    course = Course(
                        course_id=row.get('course_id', ''),
                        title=row.get('title', ''),
                        description=row.get('description', ''),
                        skills=skills,
                        rating=rating,
                        level=row.get('level') or None,
                        subject=row.get('subject') or None,
                        provider=row.get('provider') or None,
                        url=row.get('url') or None,
                        duration=row.get('duration') or None,
                        organization=row.get('organization') or None,
                        instructor=row.get('instructor') or None
                    )
                    
                    self.courses.append(course)
                    self.course_descriptions.append(course.description)
                
                except Exception as e:
                    print(f"Error loading course: {e}")
                    continue
        
        return self.courses
    
    def build_embeddings(self) -> np.ndarray:
        """
        Build embeddings for all course descriptions.
        
        Returns:
            Numpy array of course embeddings
        """
        if not self.courses:
            raise ValueError("No courses loaded. Call load_from_csv() first.")
        
        # Encode descriptions
        embeddings = encode_texts(self.course_descriptions)
        self.course_embeddings = embeddings
        
        return embeddings
    
    def search_by_skill(self, skill: str, top_k: int = 10) -> List[Tuple[Course, float]]:
        """
        Search for courses teaching a specific skill.
        
        Args:
            skill: Skill name to search for
            top_k: Number of top results to return
            
        Returns:
            List of (Course, relevance_score) tuples
        """
        results = []
        
        # Exact match in skills
        for course in self.courses:
            if skill.lower() in [s.lower() for s in course.skills]:
                score = 1.0
                results.append((course, score))
        
        # Partial match in skills
        for course in self.courses:
            if course not in [c for c, _ in results]:
                for course_skill in course.skills:
                    if skill.lower() in course_skill.lower() or course_skill.lower() in skill.lower():
                        score = 0.7
                        results.append((course, score))
                        break
        
        # Sort by score and rating
        results.sort(key=lambda x: (x[1], x[0].rating or 0), reverse=True)
        
        return results[:top_k]
    
    def rank_courses_for_skill(self, skill: str, top_k: int = 10) -> List[Dict]:
        """
        Rank courses for a specific skill using semantic similarity.
        
        Args:
            skill: Skill name
            top_k: Number of top results to return
            
        Returns:
            List of course dictionaries with similarity scores
        """
        if self.course_embeddings is None:
            self.build_embeddings()
        
        # First, get exact skill matches
        exact_matches = self.search_by_skill(skill, top_k=top_k)
        
        if exact_matches:
            return [
                {
                    **course.to_dict(),
                    "relevance_score": score,
                    "match_type": "skill_match"
                }
                for course, score in exact_matches
            ]
        
        # If no exact matches, use semantic similarity but with a threshold
        skill_embedding = encode_texts(skill)
        
        # Find most similar courses
        results = find_most_similar(skill_embedding[0], self.course_embeddings, top_k=top_k * 2)
        
        ranked_courses = []
        skill_lower = skill.lower()
        
        for idx, similarity in results:
            course = self.courses[idx]
            
            # Only include if similarity is high enough (> 0.3) OR skill appears in title/description
            title_match = skill_lower in course.title.lower()
            desc_match = skill_lower in course.description.lower()
            subject_match = course.subject and skill_lower in course.subject.lower()
            
            # Boost score if there's a text match
            if title_match or desc_match or subject_match:
                similarity = max(similarity, 0.6)
            
            # Only include courses with reasonable similarity
            if similarity >= 0.35 or title_match or desc_match:
                ranked_courses.append({
                    **course.to_dict(),
                    "relevance_score": similarity,
                    "match_type": "semantic_match"
                })
        
        # Sort by relevance and rating
        ranked_courses.sort(
            key=lambda x: (x["relevance_score"], x["rating"] or 0),
            reverse=True
        )
        
        return ranked_courses[:top_k]
    
    def filter_by_level(self, level: str) -> List[Course]:
        """
        Filter courses by difficulty level.
        
        Args:
            level: Level name (e.g., "Beginner", "Intermediate")
            
        Returns:
            List of matching courses
        """
        return [c for c in self.courses if c.level and c.level.lower() == level.lower()]
    
    def filter_by_provider(self, provider: str) -> List[Course]:
        """
        Filter courses by provider.
        
        Args:
            provider: Provider name (e.g., "Coursera")
            
        Returns:
            List of matching courses
        """
        return [c for c in self.courses if c.provider and c.provider.lower() == provider.lower()]
    
    def filter_by_subject(self, subject: str) -> List[Course]:
        """
        Filter courses by subject.
        
        Args:
            subject: Subject name
            
        Returns:
            List of matching courses
        """
        return [c for c in self.courses if c.subject and c.subject.lower() == subject.lower()]
    
    def get_course_by_id(self, course_id: str) -> Optional[Course]:
        """
        Get a course by ID.
        
        Args:
            course_id: Course ID
            
        Returns:
            Course object or None if not found
        """
        for course in self.courses:
            if course.course_id == course_id:
                return course
        return None
    
    def get_statistics(self) -> Dict:
        """
        Get repository statistics.
        
        Returns:
            Dictionary with statistics
        """
        if not self.courses:
            return {"total_courses": 0}
        
        # Collect statistics
        providers = set(c.provider for c in self.courses if c.provider)
        levels = set(c.level for c in self.courses if c.level)
        subjects = set(c.subject for c in self.courses if c.subject)
        
        all_skills = set()
        for course in self.courses:
            all_skills.update(course.skills)
        
        ratings = [c.rating for c in self.courses if c.rating]
        
        return {
            "total_courses": len(self.courses),
            "providers": sorted(list(providers)),
            "levels": sorted(list(levels)),
            "subjects": sorted(list(subjects)),
            "unique_skills": len(all_skills),
            "avg_rating": sum(ratings) / len(ratings) if ratings else 0,
            "num_rated_courses": len(ratings)
        }


# Global course repository instance
_course_repository = None


def get_course_repository(csv_path: Optional[str] = None) -> CourseRepository:
    """
    Get or create the global course repository.
    
    Args:
        csv_path: Path to courses_normalized.csv (only needed on first call)
        
    Returns:
        CourseRepository instance
    """
    global _course_repository
    
    if _course_repository is None:
        _course_repository = CourseRepository()
        if csv_path:
            _course_repository.load_from_csv(csv_path)
            _course_repository.build_embeddings()
    
    return _course_repository


def load_course_repository(csv_path: str) -> CourseRepository:
    """
    Load and initialize a course repository.
    
    Args:
        csv_path: Path to courses_normalized.csv
        
    Returns:
        Initialized CourseRepository instance
    """
    repo = CourseRepository()
    repo.load_from_csv(csv_path)
    repo.build_embeddings()
    return repo
