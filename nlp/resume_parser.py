"""
Resume parser module for extracting information from resume files.

Supports .txt files and optionally .pdf files.
"""

import re
from typing import Dict, List, Optional
from pathlib import Path
import sys

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from nlp.skill_extraction import extract_and_normalize_skills


class ResumeParser:
    """Parser for resume files."""
    
    # Common section headers (case-insensitive)
    SECTION_HEADERS = {
        "education": [
            "education", "academic", "degree", "university", "college"
        ],
        "experience": [
            "experience", "work experience", "employment", "professional",
            "career", "job"
        ],
        "skills": [
            "skills", "technical skills", "competencies", "expertise"
        ],
        "projects": [
            "projects", "portfolio", "work samples"
        ],
        "certifications": [
            "certifications", "certificates", "licenses", "credentials"
        ],
        "summary": [
            "summary", "objective", "profile", "about"
        ]
    }
    
    def __init__(self):
        """Initialize the resume parser."""
        pass
    
    def parse_txt(self, file_path: str) -> Dict[str, str]:
        """
        Parse a text resume file.
        
        Args:
            file_path: Path to the .txt resume file
            
        Returns:
            Dictionary with parsed sections
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
        except UnicodeDecodeError:
            with open(file_path, 'r', encoding='latin-1') as f:
                content = f.read()
        
        return self._parse_content(content)
    
    def parse_pdf(self, file_path: str) -> Dict[str, str]:
        """
        Parse a PDF resume file.
        
        Args:
            file_path: Path to the .pdf resume file
            
        Returns:
            Dictionary with parsed sections
        """
        try:
            from pdfminer.high_level import extract_text
        except ImportError:
            raise ImportError(
                "pdfminer.six is required for PDF parsing. "
                "Install it with: pip install pdfminer.six"
            )
        
        content = extract_text(file_path)
        return self._parse_content(content)
    
    def parse(self, file_path: str) -> Dict[str, str]:
        """
        Parse a resume file (auto-detect format).
        
        Args:
            file_path: Path to the resume file (.txt or .pdf)
            
        Returns:
            Dictionary with parsed sections
        """
        path = Path(file_path)
        
        if not path.exists():
            raise FileNotFoundError(f"Resume file not found: {file_path}")
        
        if path.suffix.lower() == '.pdf':
            return self.parse_pdf(file_path)
        elif path.suffix.lower() == '.txt':
            return self.parse_txt(file_path)
        else:
            raise ValueError(f"Unsupported file format: {path.suffix}")
    
    def _parse_content(self, content: str) -> Dict[str, str]:
        """
        Parse resume content and extract sections.
        
        Args:
            content: Raw resume text
            
        Returns:
            Dictionary with parsed sections
        """
        result = {
            "raw_text": content,
            "education": "",
            "experience": "",
            "skills": "",
            "projects": "",
            "certifications": "",
            "summary": ""
        }
        
        # Split content into lines
        lines = content.split('\n')
        
        # Find section boundaries
        section_boundaries = self._find_section_boundaries(lines)
        
        # Extract sections
        for section_name, (start_idx, end_idx) in section_boundaries.items():
            section_text = '\n'.join(lines[start_idx:end_idx])
            result[section_name] = section_text.strip()
        
        return result
    
    def _find_section_boundaries(self, lines: List[str]) -> Dict[str, tuple]:
        """
        Find the start and end indices of each section.
        
        Args:
            lines: List of resume lines
            
        Returns:
            Dictionary mapping section names to (start_idx, end_idx) tuples
        """
        boundaries = {}
        section_starts = {}
        
        # Find all section headers
        for idx, line in enumerate(lines):
            line_lower = line.lower().strip()
            
            for section_name, headers in self.SECTION_HEADERS.items():
                for header in headers:
                    if header in line_lower and len(line_lower) < 50:
                        section_starts[idx] = section_name
                        break
        
        # Create boundaries
        sorted_starts = sorted(section_starts.items())
        
        for i, (start_idx, section_name) in enumerate(sorted_starts):
            # End index is the start of the next section or end of document
            if i + 1 < len(sorted_starts):
                end_idx = sorted_starts[i + 1][0]
            else:
                end_idx = len(lines)
            
            boundaries[section_name] = (start_idx, end_idx)
        
        return boundaries


def parse_resume(file_path: str) -> Dict[str, any]:
    """
    Parse a resume and extract all information.
    
    Args:
        file_path: Path to the resume file
        
    Returns:
        Dictionary with parsed resume data including extracted skills
    """
    parser = ResumeParser()
    parsed = parser.parse(file_path)
    
    # Extract skills from all sections
    all_text = ' '.join([
        parsed.get('education', ''),
        parsed.get('experience', ''),
        parsed.get('skills', ''),
        parsed.get('projects', ''),
        parsed.get('certifications', '')
    ])
    
    extracted_skills = extract_and_normalize_skills(all_text)
    
    return {
        "raw_text": parsed["raw_text"],
        "education": parsed["education"],
        "experience": parsed["experience"],
        "skills_section": parsed["skills"],
        "projects": parsed["projects"],
        "certifications": parsed["certifications"],
        "summary": parsed["summary"],
        "extracted_skills": extracted_skills
    }


def extract_skills_from_resume(file_path: str) -> List[str]:
    """
    Extract only skills from a resume file.
    
    Args:
        file_path: Path to the resume file
        
    Returns:
        List of normalized skills
    """
    parsed = parse_resume(file_path)
    return parsed["extracted_skills"]
