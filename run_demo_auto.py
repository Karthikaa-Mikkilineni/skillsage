#!/usr/bin/env python3
"""
SkillSage Auto Demo Script

Runs the system with pre-filled example inputs to demonstrate functionality.
"""

import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from nlp.role_processor import load_and_process_roles
from courses.course_repository import load_course_repository
from courses.course_preprocessor import preprocess_courses
from recommender.learning_path import generate_learning_path


def run_demo():
    """Run the SkillSage demo with example data."""
    
    data_dir = project_root / "data"
    
    print("\n" + "=" * 70)
    print("SkillSage - Personalized STEM Learning Path Recommender")
    print("AUTO DEMO MODE")
    print("=" * 70 + "\n")
    
    # Preprocess courses if needed
    courses_csv = data_dir / "courses_normalized.csv"
    if not courses_csv.exists():
        print("[Processing] Preprocessing course dataset...")
        courses_json = data_dir / "courses_raw" / "combined_dataset.json"
        result = preprocess_courses(str(courses_json), str(courses_csv))
        print(f"   [OK] Preprocessed {result['courses_saved']} courses\n")
    
    # Load components
    print("[Init] Loading SkillSage components...")
    role_processor = load_and_process_roles(str(data_dir / "job_title_des.csv"))
    course_repo = load_course_repository(str(courses_csv))
    print(f"   [OK] Loaded {len(role_processor.get_all_roles())} job roles")
    print(f"   [OK] Loaded {course_repo.get_statistics()['total_courses']} courses\n")
    
    # Example 1: Software Engineer -> ML Engineer
    print("=" * 70)
    print("EXAMPLE 1: Software Engineer -> Machine Learning Engineer")
    print("=" * 70 + "\n")
    
    example1_profile = "I have 3 years of Python experience as a software engineer. I've worked with Django and FastAPI. I know SQL and basic statistics."
    example1_skills = ["Python", "Django", "FastAPI", "SQL", "Git"]
    example1_target = "Machine Learning Engineer"
    
    print(f"Profile: {example1_profile}")
    print(f"Current Skills: {', '.join(example1_skills)}")
    print(f"Target Role: {example1_target}\n")
    
    print("[Processing] Generating learning path...\n")
    
    result1 = generate_learning_path(
        target_role_text=example1_target,
        free_text_profile=example1_profile,
        extra_skills=example1_skills,
        role_processor=role_processor,
        course_repository=course_repo
    )
    
    if result1.get("status") == "success":
        print(result1["explanation"])
        
        print(f"\n[Courses] Recommended Courses:")
        print("-" * 70)
        
        courses = result1.get("courses_path", [])[:5]  # Show top 5
        for i, course in enumerate(courses, 1):
            print(f"\n{i}. {course['title']}")
            print(f"   Skill: {course['skill']}")
            print(f"   Provider: {course['provider']} | Level: {course['level']} | Rating: {course['rating']}/5")
            if course['url']:
                print(f"   URL: {course['url']}")
    else:
        print(f"[ERROR] {result1.get('message')}")
    
    # Example 2: Data Analyst -> Data Scientist
    print("\n\n" + "=" * 70)
    print("EXAMPLE 2: Data Analyst -> Data Scientist")
    print("=" * 70 + "\n")
    
    example2_profile = "I have 2 years of experience as a data analyst. I'm proficient in SQL, Excel, and Tableau. I have basic Python knowledge."
    example2_skills = ["SQL", "Excel", "Tableau", "Python"]
    example2_target = "Data Scientist"
    
    print(f"Profile: {example2_profile}")
    print(f"Current Skills: {', '.join(example2_skills)}")
    print(f"Target Role: {example2_target}\n")
    
    print("[Processing] Generating learning path...\n")
    
    result2 = generate_learning_path(
        target_role_text=example2_target,
        free_text_profile=example2_profile,
        extra_skills=example2_skills,
        role_processor=role_processor,
        course_repository=course_repo
    )
    
    if result2.get("status") == "success":
        print(result2["explanation"])
        
        print(f"\n[Courses] Recommended Courses:")
        print("-" * 70)
        
        courses = result2.get("courses_path", [])[:5]  # Show top 5
        for i, course in enumerate(courses, 1):
            print(f"\n{i}. {course['title']}")
            print(f"   Skill: {course['skill']}")
            print(f"   Provider: {course['provider']} | Level: {course['level']} | Rating: {course['rating']}/5")
            if course['url']:
                print(f"   URL: {course['url']}")
    else:
        print(f"[ERROR] {result2.get('message')}")
    
    # Example 3: Frontend Developer -> Full Stack Developer
    print("\n\n" + "=" * 70)
    print("EXAMPLE 3: Frontend Developer -> Full Stack Developer")
    print("=" * 70 + "\n")
    
    example3_profile = "I'm a frontend developer with 4 years of experience. I'm expert in JavaScript, React, and CSS. I know HTML and basic Git."
    example3_skills = ["JavaScript", "React", "CSS", "HTML", "Git"]
    example3_target = "Full Stack Developer"
    
    print(f"Profile: {example3_profile}")
    print(f"Current Skills: {', '.join(example3_skills)}")
    print(f"Target Role: {example3_target}\n")
    
    print("[Processing] Generating learning path...\n")
    
    result3 = generate_learning_path(
        target_role_text=example3_target,
        free_text_profile=example3_profile,
        extra_skills=example3_skills,
        role_processor=role_processor,
        course_repository=course_repo
    )
    
    if result3.get("status") == "success":
        print(result3["explanation"])
        
        print(f"\n[Courses] Recommended Courses:")
        print("-" * 70)
        
        courses = result3.get("courses_path", [])[:5]  # Show top 5
        for i, course in enumerate(courses, 1):
            print(f"\n{i}. {course['title']}")
            print(f"   Skill: {course['skill']}")
            print(f"   Provider: {course['provider']} | Level: {course['level']} | Rating: {course['rating']}/5")
            if course['url']:
                print(f"   URL: {course['url']}")
    else:
        print(f"[ERROR] {result3.get('message')}")
    
    print("\n\n" + "=" * 70)
    print("Demo Complete!")
    print("=" * 70 + "\n")
    
    print("For interactive mode, run: python run_demo_cli.py")
    print("For API server, run: python run_demo_api.py\n")


if __name__ == "__main__":
    try:
        run_demo()
    except Exception as e:
        print(f"\n[ERROR] {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
