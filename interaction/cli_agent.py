"""
Interactive CLI agent for SkillSage.

Provides a conversational interface for users to get learning path recommendations.
"""

import os
from typing import Dict, Optional, List
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from recommender.learning_path import generate_learning_path
from nlp.role_processor import get_role_processor
from courses.course_repository import get_course_repository


class CLIAgent:
    """Interactive CLI agent for SkillSage."""
    
    def __init__(self):
        """Initialize the CLI agent."""
        self.user_data = {
            "free_text_profile": None,
            "resume_path": None,
            "extra_skills": [],
            "target_role": None
        }
    
    def greet(self):
        """Print greeting and introduction."""
        print("\n" + "=" * 60)
        print("Welcome to SkillSage - Personalized STEM Learning Path")
        print("=" * 60)
        print("\nSkillSage helps you:")
        print("  - Identify skill gaps for your target job role")
        print("  - Get personalized course recommendations")
        print("  - Plan your learning journey with a structured path")
        print("\nLet's get started!\n")
    
    def ask_for_resume(self) -> bool:
        """Ask user if they want to provide a resume."""
        while True:
            response = input("[Resume] Do you have a resume file to analyze? (yes/no): ").strip().lower()
            
            if response in ['yes', 'y']:
                resume_path = input("   Enter the path to your resume (.txt or .pdf): ").strip()
                
                if os.path.exists(resume_path):
                    self.user_data["resume_path"] = resume_path
                    print(f"   [OK] Resume loaded: {resume_path}\n")
                    return True
                else:
                    print(f"   [ERROR] File not found: {resume_path}")
                    print("   Please try again or skip this step.\n")
            
            elif response in ['no', 'n']:
                print("   Skipping resume upload.\n")
                return False
            
            else:
                print("   Please enter 'yes' or 'no'.\n")
    
    def ask_for_background(self) -> bool:
        """Ask user to describe their background."""
        print("[Background] Tell us about your background (optional)")
        print("   You can mention your education, experience, skills, etc.")
        print("   (Press Enter twice when done, or type 'skip' to skip)\n")
        
        lines = []
        empty_count = 0
        
        while True:
            line = input("   > ").strip()
            
            if line.lower() == 'skip':
                break
            
            if line == '':
                empty_count += 1
                if empty_count >= 2:
                    break
            else:
                empty_count = 0
                lines.append(line)
        
        if lines:
            self.user_data["free_text_profile"] = ' '.join(lines)
            print(f"\n   [OK] Profile recorded ({len(lines)} lines)\n")
            return True
        
        return False
    
    def ask_for_skills(self) -> bool:
        """Ask user to list their skills."""
        print("[Skills] List your technical skills (optional)")
        print("   Enter skills separated by commas (e.g., Python, SQL, React)")
        print("   Or press Enter to skip.\n")
        
        skills_input = input("   > ").strip()
        
        if skills_input:
            skills = [s.strip() for s in skills_input.split(',')]
            self.user_data["extra_skills"] = skills
            print(f"   [OK] Added {len(skills)} skills\n")
            return True
        
        return False
    
    def ask_for_target_role(self) -> str:
        """Ask user for their target job role."""
        print("[Target Role] What is your target job role?")
        print("   (e.g., Machine Learning Engineer, Data Scientist, Full Stack Developer)\n")
        
        while True:
            target_role = input("   > ").strip()
            
            if target_role:
                self.user_data["target_role"] = target_role
                print(f"   [OK] Target role: {target_role}\n")
                return target_role
            else:
                print("   Please enter a job role.\n")
    
    def run_interactive_session(self) -> Dict:
        """Run the full interactive session."""
        self.greet()
        
        # Collect user information
        self.ask_for_resume()
        self.ask_for_background()
        self.ask_for_skills()
        target_role = self.ask_for_target_role()
        
        # Generate learning path
        print("[Processing] Analyzing your profile and generating learning path...")
        print("   (This may take a moment...)\n")
        
        try:
            result = generate_learning_path(
                target_role_text=target_role,
                free_text_profile=self.user_data["free_text_profile"],
                resume_path=self.user_data["resume_path"],
                extra_skills=self.user_data["extra_skills"]
            )
            
            return result
        
        except Exception as e:
            print(f"\n[ERROR] {str(e)}\n")
            return {"status": "error", "message": str(e)}
    
    def display_results(self, result: Dict):
        """Display the learning path results."""
        if result.get("status") == "error":
            print(f"\n[ERROR] {result.get('message', 'Unknown error')}\n")
            return
        
        print("\n" + "=" * 60)
        print("Your Personalized Learning Path")
        print("=" * 60)
        
        # Print explanation
        if "explanation" in result:
            print(result["explanation"])
        
        # Print skills path
        print(f"\n[Learning Sequence] Recommended Skills:")
        print("-" * 40)
        
        skills_path = result.get("skills_path", [])
        if skills_path:
            for i, skill in enumerate(skills_path, 1):
                print(f"  {i}. {skill}")
        else:
            print("  [OK] No additional skills needed!")
        
        # Print course recommendations
        print(f"\n[Courses] Recommended Courses:")
        print("-" * 40)
        
        courses = result.get("courses_path", [])
        if courses:
            current_skill = None
            for course in courses:
                skill = course.get("skill", "")
                
                if skill != current_skill:
                    print(f"\n  For {skill}:")
                    current_skill = skill
                
                title = course.get("title", "")
                provider = course.get("provider", "")
                rating = course.get("rating", 0)
                level = course.get("level", "")
                url = course.get("url", "")
                
                print(f"    • {title}")
                print(f"      Provider: {provider} | Level: {level} | Rating: {rating}/5")
                if url:
                    print(f"      URL: {url}")
        else:
            print("  No courses found for your learning path.")
        
        # Print effort estimate
        print(f"\n[Effort] Learning Effort Estimate:")
        print("-" * 40)
        
        effort = result.get("learning_effort", {})
        print(f"  Total estimated hours: {effort.get('total_estimated_hours', 0)}")
        print(f"  Estimated duration: {effort.get('estimated_weeks', 0):.1f} weeks (at 10 hrs/week)")
        
        # Print difficulty
        difficulty = result.get("path_difficulty", {})
        print(f"  Difficulty level: {difficulty.get('difficulty_level', 'Unknown')}")
        
        print("\n" + "=" * 60)
        print("Good luck on your learning journey!")
        print("=" * 60 + "\n")


def run_cli():
    """Run the SkillSage CLI agent."""
    agent = CLIAgent()
    result = agent.run_interactive_session()
    agent.display_results(result)
