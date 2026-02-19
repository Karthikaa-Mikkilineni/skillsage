#!/usr/bin/env python3
"""
SkillSage API Demo Script

Starts the FastAPI server for SkillSage.
"""

import sys
import os
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from nlp.role_processor import load_and_process_roles
from courses.course_repository import load_course_repository
from courses.course_preprocessor import preprocess_courses


def ensure_data_files():
    """Ensure all required data files exist and are preprocessed."""
    
    data_dir = project_root / "data"
    
    # Check job titles CSV
    job_titles_csv = data_dir / "job_title_des.csv"
    if not job_titles_csv.exists():
        print("[ERROR] job_title_des.csv not found")
        print(f"   Expected at: {job_titles_csv}")
        return False
    
    # Check raw courses JSON
    courses_json = data_dir / "courses_raw" / "combined_dataset.json"
    if not courses_json.exists():
        print("[ERROR] combined_dataset.json not found")
        print(f"   Expected at: {courses_json}")
        return False
    
    # Preprocess courses if needed
    courses_csv = data_dir / "courses_normalized.csv"
    if not courses_csv.exists():
        print("[Processing] Preprocessing course dataset...")
        try:
            result = preprocess_courses(str(courses_json), str(courses_csv))
            print(f"   [OK] Preprocessed {result['courses_saved']} courses")
        except Exception as e:
            print(f"[ERROR] Error preprocessing courses: {e}")
            return False
    
    return True


def initialize_components():
    """Initialize NLP and course components."""
    
    data_dir = project_root / "data"
    
    print("[Init] Initializing SkillSage components...")
    
    try:
        # Load roles
        print("   Loading job roles...")
        role_processor = load_and_process_roles(str(data_dir / "job_title_des.csv"))
        print(f"   [OK] Loaded {len(role_processor.get_all_roles())} job roles")
        
        # Load courses
        print("   Loading course catalog...")
        course_repo = load_course_repository(str(data_dir / "courses_normalized.csv"))
        stats = course_repo.get_statistics()
        print(f"   [OK] Loaded {stats['total_courses']} courses")
        
        return True
    
    except Exception as e:
        print(f"[ERROR] Error initializing components: {e}")
        return False


def main():
    """Main entry point for API server."""
    
    print("\n" + "=" * 60)
    print("SkillSage API Server")
    print("=" * 60 + "\n")
    
    # Ensure data files
    print("[Files] Checking data files...")
    if not ensure_data_files():
        print("\n[ERROR] Cannot proceed without required data files.")
        return 1
    
    print("   [OK] All data files present\n")
    
    # Initialize components
    if not initialize_components():
        print("\n[ERROR] Failed to initialize components.")
        return 1
    
    print("\n" + "=" * 60)
    print("[Server] Starting FastAPI server...\n")
    
    try:
        import uvicorn
        from api.main import app
        
        print("[Info] API Documentation:")
        print("   Swagger UI: http://localhost:8000/docs")
        print("   ReDoc: http://localhost:8000/redoc")
        print("\n" + "=" * 60 + "\n")
        
        uvicorn.run(
            app,
            host="0.0.0.0",
            port=8000,
            log_level="info"
        )
        
        return 0
    
    except KeyboardInterrupt:
        print("\n\nServer stopped.")
        return 0
    
    except Exception as e:
        print(f"\n[ERROR] Error starting server: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
