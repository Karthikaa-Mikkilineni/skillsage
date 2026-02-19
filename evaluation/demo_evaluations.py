"""
Demo evaluation scripts for SkillSage.

Runs small experiments to validate system components.
"""

from typing import List, Dict
from pathlib import Path
import sys

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from nlp.skill_extraction import extract_and_normalize_skills
from nlp.role_processor import load_and_process_roles
from courses.course_repository import load_course_repository
from evaluation.extraction_metrics import evaluate_extraction
from evaluation.ranking_metrics import evaluate_ranking


def evaluate_skill_extraction() -> Dict:
    """
    Evaluate skill extraction on sample texts.
    
    Returns:
        Dictionary with evaluation results
    """
    print("\n" + "=" * 60)
    print("📊 Skill Extraction Evaluation")
    print("=" * 60)
    
    # Sample test cases
    test_cases = [
        {
            "text": "I have 5 years of Python programming and machine learning experience with TensorFlow",
            "gold": ["Python", "Machine Learning", "TensorFlow"]
        },
        {
            "text": "Proficient in Java, SQL, and Docker. Experience with AWS and Kubernetes",
            "gold": ["Java", "SQL", "Docker", "AWS", "Kubernetes"]
        },
        {
            "text": "Expert in React, Node.js, and MongoDB. Full stack web development",
            "gold": ["React", "Node.js", "MongoDB", "Web Development"]
        },
        {
            "text": "Data scientist with expertise in pandas, NumPy, scikit-learn, and statistical analysis",
            "gold": ["Pandas", "NumPy", "Scikit-learn", "Statistics"]
        }
    ]
    
    results = []
    
    for i, test in enumerate(test_cases, 1):
        text = test["text"]
        gold = test["gold"]
        
        # Extract skills
        predicted = extract_and_normalize_skills(text)
        
        # Evaluate
        metrics = evaluate_extraction(predicted, gold)
        
        results.append({
            "test_id": i,
            "text": text,
            "predicted": predicted,
            "gold": gold,
            "metrics": metrics
        })
        
        print(f"\nTest {i}:")
        print(f"  Text: {text}")
        print(f"  Gold: {gold}")
        print(f"  Predicted: {predicted}")
        print(f"  Precision: {metrics['precision']:.2f}")
        print(f"  Recall: {metrics['recall']:.2f}")
        print(f"  F1: {metrics['f1']:.2f}")
    
    # Compute averages
    avg_precision = sum(r["metrics"]["precision"] for r in results) / len(results)
    avg_recall = sum(r["metrics"]["recall"] for r in results) / len(results)
    avg_f1 = sum(r["metrics"]["f1"] for r in results) / len(results)
    
    print(f"\n{'─' * 60}")
    print(f"Average Precision: {avg_precision:.2f}")
    print(f"Average Recall: {avg_recall:.2f}")
    print(f"Average F1: {avg_f1:.2f}")
    
    return {
        "test_cases": results,
        "avg_precision": avg_precision,
        "avg_recall": avg_recall,
        "avg_f1": avg_f1
    }


def evaluate_role_matching(role_processor) -> Dict:
    """
    Evaluate role matching on sample queries.
    
    Args:
        role_processor: RoleProcessor instance
        
    Returns:
        Dictionary with evaluation results
    """
    print("\n" + "=" * 60)
    print("🎯 Role Matching Evaluation")
    print("=" * 60)
    
    # Sample test cases
    test_cases = [
        {
            "query": "Machine Learning Engineer",
            "expected": "Machine Learning Engineer"
        },
        {
            "query": "ML Engineer",
            "expected": "Machine Learning Engineer"
        },
        {
            "query": "Data Scientist",
            "expected": "Data Scientist"
        },
        {
            "query": "Full Stack Web Developer",
            "expected": "Full Stack Developer"
        },
        {
            "query": "DevOps and Cloud Engineer",
            "expected": "DevOps Engineer"
        }
    ]
    
    results = []
    matches = 0
    
    for i, test in enumerate(test_cases, 1):
        query = test["query"]
        expected = test["expected"]
        
        # Find closest role
        matched_role, confidence = role_processor.find_closest_role(query, threshold=0.0)
        
        is_correct = matched_role == expected if matched_role else False
        if is_correct:
            matches += 1
        
        results.append({
            "test_id": i,
            "query": query,
            "expected": expected,
            "matched": matched_role,
            "confidence": confidence,
            "correct": is_correct
        })
        
        status = "✓" if is_correct else "✗"
        print(f"\n{status} Test {i}:")
        print(f"  Query: {query}")
        print(f"  Expected: {expected}")
        print(f"  Matched: {matched_role}")
        print(f"  Confidence: {confidence:.2f}")
    
    accuracy = matches / len(test_cases)
    
    print(f"\n{'─' * 60}")
    print(f"Accuracy: {accuracy:.2f} ({matches}/{len(test_cases)})")
    
    return {
        "test_cases": results,
        "accuracy": accuracy,
        "matches": matches,
        "total": len(test_cases)
    }


def evaluate_course_ranking(course_repo) -> Dict:
    """
    Evaluate course ranking on sample skills.
    
    Args:
        course_repo: CourseRepository instance
        
    Returns:
        Dictionary with evaluation results
    """
    print("\n" + "=" * 60)
    print("📚 Course Ranking Evaluation")
    print("=" * 60)
    
    # Sample skills to search for
    test_skills = [
        "Python",
        "Machine Learning",
        "React",
        "Docker",
        "SQL"
    ]
    
    results = []
    
    for skill in test_skills:
        try:
            ranked_courses = course_repo.rank_courses_for_skill(skill, top_k=5)
            
            print(f"\nTop courses for '{skill}':")
            for i, course in enumerate(ranked_courses[:3], 1):
                title = course.get("title", "")
                provider = course.get("provider", "")
                rating = course.get("rating", 0)
                relevance = course.get("relevance_score", 0)
                
                print(f"  {i}. {title}")
                print(f"     Provider: {provider} | Rating: {rating}/5 | Relevance: {relevance:.2f}")
            
            results.append({
                "skill": skill,
                "num_courses": len(ranked_courses),
                "top_course": ranked_courses[0]["title"] if ranked_courses else None
            })
        
        except Exception as e:
            print(f"\n✗ Error ranking courses for '{skill}': {e}")
            results.append({
                "skill": skill,
                "error": str(e)
            })
    
    return {
        "test_skills": test_skills,
        "results": results
    }


def run_all_evaluations():
    """Run all evaluation tests."""
    
    print("\n" + "=" * 70)
    print("SkillSage Evaluation Suite")
    print("=" * 70)
    
    # Evaluation 1: Skill Extraction
    extraction_results = evaluate_skill_extraction()
    
    # Evaluation 2: Role Matching
    try:
        data_dir = Path(__file__).parent.parent / "data"
        role_processor = load_and_process_roles(str(data_dir / "job_title_des.csv"))
        role_results = evaluate_role_matching(role_processor)
    except Exception as e:
        print(f"\n❌ Could not run role matching evaluation: {e}")
        role_results = None
    
    # Evaluation 3: Course Ranking
    try:
        course_repo = load_course_repository(str(data_dir / "courses_normalized.csv"))
        course_results = evaluate_course_ranking(course_repo)
    except Exception as e:
        print(f"\n❌ Could not run course ranking evaluation: {e}")
        course_results = None
    
    # Summary
    print("\n" + "=" * 70)
    print("📊 Evaluation Summary")
    print("=" * 70)
    
    print(f"\n✓ Skill Extraction:")
    print(f"  Average F1: {extraction_results['avg_f1']:.2f}")
    
    if role_results:
        print(f"\n✓ Role Matching:")
        print(f"  Accuracy: {role_results['accuracy']:.2f}")
    
    if course_results:
        print(f"\n✓ Course Ranking:")
        print(f"  Skills tested: {len(course_results['test_skills'])}")
    
    print("\n" + "=" * 70 + "\n")


if __name__ == "__main__":
    run_all_evaluations()
