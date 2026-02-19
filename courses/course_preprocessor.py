"""
Course preprocessing module for normalizing MOOC datasets.

Converts raw course data into a unified CSV format.
"""

import json
import csv
from typing import Dict, List, Optional, Any
from pathlib import Path
import uuid
import sys

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from nlp.skill_extraction import normalize_skills


class CoursePreprocessor:
    """Preprocessor for course datasets."""
    
    # Standard course schema
    SCHEMA = [
        "course_id", "title", "description", "skills", "rating", 
        "level", "subject", "provider", "url", "duration", "organization", "instructor"
    ]
    
    def __init__(self):
        """Initialize the course preprocessor."""
        self.courses = []
    
    def load_json_dataset(self, json_path: str) -> List[Dict]:
        """
        Load courses from JSON dataset.
        
        Args:
            json_path: Path to combined_dataset.json
            
        Returns:
            List of normalized course dictionaries
        """
        if not Path(json_path).exists():
            raise FileNotFoundError(f"JSON dataset not found: {json_path}")
        
        with open(json_path, 'r', encoding='utf-8') as f:
            raw_courses = json.load(f)
        
        self.courses = []
        
        for raw_course in raw_courses:
            normalized = self._normalize_course(raw_course)
            if normalized:
                self.courses.append(normalized)
        
        return self.courses
    
    def _normalize_course(self, raw_course: Dict[str, Any]) -> Optional[Dict]:
        """
        Normalize a single course record.
        
        Args:
            raw_course: Raw course data from JSON
            
        Returns:
            Normalized course dictionary or None if invalid
        """
        try:
            # Extract and clean fields
            title = str(raw_course.get('course_name', '')).strip()
            if not title:
                return None
            
            description = str(raw_course.get('description', '')).strip()
            
            # Handle skills field (may be string or list)
            skills_raw = raw_course.get('skills', [])
            if isinstance(skills_raw, str):
                # Split by comma if string
                skills = [s.strip() for s in skills_raw.split(',')]
            elif isinstance(skills_raw, list):
                skills = [str(s).strip() for s in skills_raw]
            else:
                skills = []
            
            # Normalize skills
            skills = normalize_skills(skills)
            
            # Extract other fields
            rating = raw_course.get('rating')
            if rating:
                try:
                    rating = float(rating)
                except (ValueError, TypeError):
                    rating = None
            
            level = str(raw_course.get('level', '')).strip() or None
            subject = str(raw_course.get('subject', '')).strip() or None
            provider = str(raw_course.get('provider', '')).strip() or None
            url = str(raw_course.get('url', '')).strip() or None
            duration = str(raw_course.get('Duration', '')).strip() or None
            organization = str(raw_course.get('organization', '')).strip() or None
            instructor = str(raw_course.get('instructor', '')).strip() or None
            
            # Generate unique course ID
            course_id = str(uuid.uuid4())[:8]
            
            return {
                "course_id": course_id,
                "title": title,
                "description": description,
                "skills": '|'.join(skills),  # Store as pipe-separated string
                "rating": rating,
                "level": level,
                "subject": subject,
                "provider": provider,
                "url": url,
                "duration": duration,
                "organization": organization,
                "instructor": instructor
            }
        
        except Exception as e:
            print(f"Error normalizing course: {e}")
            return None
    
    def save_to_csv(self, output_path: str) -> int:
        """
        Save normalized courses to CSV.
        
        Args:
            output_path: Path to output CSV file
            
        Returns:
            Number of courses saved
        """
        if not self.courses:
            raise ValueError("No courses loaded. Call load_json_dataset() first.")
        
        # Ensure output directory exists
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=self.SCHEMA)
            writer.writeheader()
            
            for course in self.courses:
                # Ensure all fields are present
                row = {field: course.get(field, '') for field in self.SCHEMA}
                writer.writerow(row)
        
        return len(self.courses)
    
    def get_statistics(self) -> Dict[str, Any]:
        """
        Get statistics about loaded courses.
        
        Returns:
            Dictionary with statistics
        """
        if not self.courses:
            return {"total_courses": 0}
        
        # Count courses by provider
        providers = {}
        for course in self.courses:
            provider = course.get('provider', 'Unknown')
            providers[provider] = providers.get(provider, 0) + 1
        
        # Count courses by level
        levels = {}
        for course in self.courses:
            level = course.get('level', 'Unknown')
            levels[level] = levels.get(level, 0) + 1
        
        # Count courses by subject
        subjects = {}
        for course in self.courses:
            subject = course.get('subject', 'Unknown')
            subjects[subject] = subjects.get(subject, 0) + 1
        
        # Collect all skills
        all_skills = set()
        for course in self.courses:
            skills_str = course.get('skills', '')
            if skills_str:
                skills = skills_str.split('|')
                all_skills.update(skills)
        
        return {
            "total_courses": len(self.courses),
            "providers": providers,
            "levels": levels,
            "subjects": subjects,
            "unique_skills": len(all_skills),
            "avg_rating": sum(c.get('rating') or 0 for c in self.courses) / len(self.courses)
        }


def preprocess_courses(json_path: str, output_csv_path: str) -> Dict[str, Any]:
    """
    Preprocess course dataset from JSON to CSV.
    
    Args:
        json_path: Path to combined_dataset.json
        output_csv_path: Path to output CSV file
        
    Returns:
        Dictionary with preprocessing statistics
    """
    preprocessor = CoursePreprocessor()
    
    print(f"Loading courses from {json_path}...")
    preprocessor.load_json_dataset(json_path)
    
    print(f"Saving {len(preprocessor.courses)} courses to {output_csv_path}...")
    num_saved = preprocessor.save_to_csv(output_csv_path)
    
    stats = preprocessor.get_statistics()
    
    return {
        "status": "success",
        "courses_loaded": len(preprocessor.courses),
        "courses_saved": num_saved,
        "output_path": output_csv_path,
        "statistics": stats
    }
