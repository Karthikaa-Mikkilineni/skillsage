import json
from pathlib import Path

data_dir = Path(__file__).parent.parent / "data" / "courses_raw"
courses = json.load(open(data_dir / "combined_dataset.json"))

game_keywords = ['unity', 'unreal', 'game', 'c#', 'c++', '3d', 'graphics', 'shader', 'opengl', 'directx', 'blender']

game_courses = []
for c in courses:
    skills_lower = c['skills'].lower()
    name_lower = c['course_name'].lower()
    if any(kw in skills_lower or kw in name_lower for kw in game_keywords):
        game_courses.append(c)

print(f"Game-related courses: {len(game_courses)}")
for c in game_courses:
    print(f"  - {c['course_name']}: {c['skills']}")
