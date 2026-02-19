# SkillSage Command Guide

## Overview

SkillSage operates on a **command-based system** that allows both end users and developers to interact with the AI in a structured way.

---

## 🎯 Core Commands

### 1. **generate_learning_path**
Generate a personalized learning path based on user profile and target role.

**When to use**: User wants a complete learning roadmap from current skills to target role.

**User-friendly prompt template**:
```
My background: [field, education, experience]
My current skills: [what you already know]
My target role: [job title or goal]
Time I can commit: [hours/week and total months]
Preferences: [platforms, budget, difficulty]
```

**Example user input**:
```
My background: 2nd-year CS student
My current skills: Python basics, statistics fundamentals
My target role: Machine Learning Engineer
Time I can commit: 10 hours/week for 1 year
Preferences: Mostly free courses, beginner to intermediate difficulty
```

**Backend command** (JSON):
```json
{
  "command": "generate_learning_path",
  "user_profile": {
    "name": "Alex",
    "background": "2nd-year CS student",
    "current_skills": ["Python basics", "Statistics fundamentals"],
    "known_tools": ["Jupyter", "Git"],
    "experience_years": 1
  },
  "target_role": "Machine Learning Engineer",
  "constraints": {
    "time_horizon_months": 12,
    "hours_per_week": 10,
    "preferred_platforms": ["Coursera", "edX", "free"],
    "budget": "low",
    "difficulty": "beginner_to_intermediate"
  },
  "job_description_snippet": "Required: Python, ML algorithms, TensorFlow, statistics, linear algebra. Preferred: Deep learning, NLP."
}
```

**Expected response**:
```json
{
  "skills_path": [
    "Linear Algebra Fundamentals",
    "Advanced Python for ML",
    "Machine Learning Algorithms",
    "Deep Learning with TensorFlow",
    "NLP Basics"
  ],
  "courses_path": [
    {
      "skill": "Linear Algebra Fundamentals",
      "course_id": "3blue1brown_linalg",
      "course_title": "Essence of Linear Algebra",
      "reason": "Free, visual introduction to linear algebra concepts essential for ML.",
      "estimated_hours": 12,
      "difficulty": "Beginner"
    },
    {
      "skill": "Advanced Python for ML",
      "course_id": "coursera_py_ml_201",
      "course_title": "Python for Machine Learning",
      "reason": "Covers NumPy, pandas, scikit-learn; bridges your Python basics to ML applications.",
      "estimated_hours": 30,
      "difficulty": "Intermediate"
    }
  ],
  "explanation": "Your path starts with linear algebra because it's foundational for understanding ML algorithms. We then deepen your Python skills with ML-specific libraries, move into core ML algorithms, and finally explore advanced topics like deep learning and NLP.",
  "metrics": {
    "estimated_total_hours": 150,
    "estimated_months": 11,
    "courses_count": 8,
    "avg_rating": 4.7
  }
}
```

---

### 2. **skill_gap_analysis**
Identify gaps between current skills and target role requirements.

**When to use**: User wants to understand what they're missing before committing to a full path.

**User-friendly prompt**:
```
My current skills: [list what you know]
Target role: [job title]
```

**Example**:
```
My current skills: Python, Excel, basic SQL
Target role: Data Scientist
```

**Backend command**:
```json
{
  "command": "skill_gap_analysis",
  "current_skills": ["Python", "Excel", "basic SQL"],
  "target_role": "Data Scientist",
  "job_description": "Required: Python, SQL, statistics, machine learning, data visualization. Preferred: Deep learning, cloud platforms."
}
```

**Expected response**:
```json
{
  "normalized_current_skills": ["Python", "SQL", "Excel"],
  "normalized_target_skills": ["Python", "SQL", "Statistics", "Machine Learning", "Data Visualization", "Deep Learning", "Cloud Platforms"],
  "skill_gaps": [
    {
      "skill": "Statistics",
      "importance": "critical",
      "current_level": "none",
      "target_level": "intermediate"
    },
    {
      "skill": "Machine Learning",
      "importance": "critical",
      "current_level": "none",
      "target_level": "intermediate"
    },
    {
      "skill": "Data Visualization",
      "importance": "important",
      "current_level": "none",
      "target_level": "intermediate"
    },
    {
      "skill": "Deep Learning",
      "importance": "nice_to_have",
      "current_level": "none",
      "target_level": "beginner"
    }
  ],
  "gap_analysis": "You have a solid Python foundation and basic SQL skills. The main gaps are statistics, machine learning, and data visualization—all critical for a Data Scientist role.",
  "priority_order": ["Statistics", "Machine Learning", "Data Visualization", "Deep Learning"]
}
```

---

### 3. **explain_path**
Get a human-friendly explanation of a learning path.

**When to use**: User wants to understand WHY each step is included and how it helps.

**User-friendly prompt**:
```
Explain this learning path to me in simple terms.
```

**Backend command**:
```json
{
  "command": "explain_path",
  "path": { /* full learning path object */ }
}
```

**Expected response**:
```json
{
  "milestones": [
    {
      "name": "Foundation",
      "skills": ["Statistics", "Python for Data Science"],
      "estimated_weeks": 6,
      "description": "Build statistical thinking and strengthen Python for data tasks. This foundation is crucial because ML algorithms are built on statistical principles."
    },
    {
      "name": "Core ML",
      "skills": ["Machine Learning Algorithms", "Data Visualization"],
      "estimated_weeks": 8,
      "description": "Learn the core ML algorithms and how to visualize results. Visualization helps you communicate findings to stakeholders."
    }
  ],
  "explanation": "Your path is structured to build from fundamentals upward. Statistics first because it underpins all ML. Then core algorithms, then visualization to communicate results. Finally, deep learning for advanced applications.",
  "timeline_summary": "Total: 5 months, ~10 hours/week",
  "encouragement": "You're starting from a strong Python foundation! The path is designed to leverage what you know while filling critical gaps. Most learners find the statistics → ML progression very satisfying."
}
```

---

### 4. **refine_path**
Adjust an existing path based on new constraints or feedback.

**When to use**: User wants to modify an existing path (e.g., "Make it faster", "Easier courses", "Different platform").

**User-friendly prompt**:
```
I'd like to adjust my learning path because: [reason]
New constraint: [time, budget, difficulty, platform]
```

**Examples**:
```
"I only want beginner-friendly courses."
"Reduce this plan to 3 months and prioritize core skills."
"I prefer Udemy courses only."
```

**Backend command**:
```json
{
  "command": "refine_path",
  "existing_path": { /* full path object */ },
  "feedback": "SQL felt too advanced, prefer more beginner-friendly and slower pace.",
  "new_constraints": {
    "time_horizon_months": 8,
    "hours_per_week": 4,
    "preferred_platforms": ["Coursera", "Udemy"],
    "budget": "low",
    "difficulty": "beginner"
  }
}
```

**Expected response**:
```json
{
  "refinement_suggestions": [
    {
      "change": "Replace advanced SQL course with beginner SQL course",
      "reason": "User prefers beginner pace",
      "impact": "Adds 1 week but improves confidence"
    },
    {
      "change": "Extend timeline from 6 to 8 months",
      "reason": "Reduce from 8 to 4 hours/week",
      "impact": "More manageable, better retention"
    }
  ],
  "refined_path": { /* updated path */ },
  "explanation": "I've adjusted your path to be more beginner-friendly. The SQL course is now a gentler introduction, and I've spread everything over 8 months instead of 6. This should feel much more manageable at 4 hours/week."
}
```

---

### 5. **update_progress**
Update progress after completing courses and get next steps.

**When to use**: User has finished some courses and wants recommendations for what's next.

**User-friendly prompt**:
```
I've completed: [list of courses]
I skipped: [any courses you skipped]
Feedback: [how did it go?]
```

**Example**:
```
I've completed: Python for Data Science, Statistics Fundamentals
I skipped: Advanced SQL (too hard)
Feedback: Python course was great, statistics was challenging but doable. I'd prefer slower-paced courses.
```

**Backend command**:
```json
{
  "command": "update_progress",
  "user_profile": { /* user profile */ },
  "completed_courses": ["coursera_py_ds_101", "edx_stats_201"],
  "skipped_courses": ["udemy_sql_advanced"],
  "existing_path": { /* original path */ },
  "feedback": "SQL was too hard, prefer slower pace. Python and stats were good."
}
```

**Expected response**:
```json
{
  "completed_summary": "Great progress! You've completed Python for Data Science and Statistics Fundamentals. You now have solid foundations in both areas.",
  "next_steps": [
    {
      "skill": "Data Visualization",
      "course_id": "coursera_tableau_101",
      "course_title": "Tableau for Data Visualization",
      "reason": "Now that you understand statistics, visualizing data will help you communicate findings. Tableau is beginner-friendly.",
      "estimated_hours": 20
    },
    {
      "skill": "Machine Learning Basics",
      "course_id": "coursera_ml_beginner",
      "course_title": "Machine Learning for Beginners",
      "reason": "With Python and stats under your belt, you're ready for ML. This course takes a gentle approach.",
      "estimated_hours": 30
    }
  ],
  "encouragement": "You're doing great! Skipping the advanced SQL is fine—you can always come back to it later. The path ahead focuses on visualization and ML, which will be more immediately rewarding.",
  "updated_timeline": "Remaining: 4 months at current pace"
}
```

---

### 6. **recommend_courses**
Get course recommendations for specific skills.

**When to use**: User wants to find courses for a particular skill without a full path.

**User-friendly prompt**:
```
Recommend courses for: [skill name]
Constraints: [platform, budget, difficulty]
```

**Example**:
```
Recommend courses for: Data Visualization
Constraints: Coursera only, free or low-cost, beginner-friendly
```

**Backend command**:
```json
{
  "command": "recommend_courses",
  "skill": "Data Visualization",
  "constraints": {
    "preferred_platforms": ["Coursera"],
    "budget": "low",
    "difficulty": "beginner"
  }
}
```

**Expected response**:
```json
{
  "skill": "Data Visualization",
  "recommendations": [
    {
      "course_id": "coursera_tableau_101",
      "title": "Tableau for Data Visualization",
      "platform": "Coursera",
      "rating": 4.7,
      "duration_hours": 20,
      "level": "Beginner",
      "price": "Free (audit) or $49",
      "reason": "Highly rated, beginner-friendly introduction to Tableau."
    }
  ]
}
```

---

## 📋 Command Execution Flow

```
User Input (Natural Language)
    ↓
Parse into Structured Command (JSON)
    ↓
Send to Backend CommandExecutor
    ↓
LLM processes with System Prompt
    ↓
Orchestrate: SBERT + Neo4j + Dijkstra
    ↓
Generate Response (JSON)
    ↓
Format for User (Natural Language)
    ↓
Display in Dashboard/API
```

---

## 🎨 UI Examples for Users

### Example 1: Dashboard Form
```
┌─────────────────────────────────────┐
│ 🎓 SkillSage - Generate Learning Path │
├─────────────────────────────────────┤
│                                     │
│ My Background:                      │
│ [Mechanical Engineering Undergrad]  │
│                                     │
│ My Current Skills:                  │
│ [Python basics, Excel, Statistics]  │
│                                     │
│ Target Role:                        │
│ [Data Analyst]                      │
│                                     │
│ Time I Can Commit:                  │
│ [8 hours/week for 6 months]         │
│                                     │
│ Preferences:                        │
│ ☑ Coursera  ☑ edX  ☐ Udemy         │
│ Budget: [Low]                       │
│ Difficulty: [Beginner to Intermediate]
│                                     │
│ [Generate Path] [See Examples]      │
└─────────────────────────────────────┘
```

### Example 2: Chatbot Interface
```
User: "I'm a 2nd-year CS student with Python and stats basics. 
       I want to become an ML engineer in 1 year, 10 hours/week."

SkillSage: "Great! Let me analyze your profile and create a path...

Your Skill Gaps:
- Linear Algebra (critical)
- Advanced Python (critical)
- ML Algorithms (critical)
- Deep Learning (important)

I've created a 12-month path with 8 courses. Would you like me to:
1. Show the full path
2. Explain why each course is included
3. Adjust for different constraints"
```

---

## 🔧 Backend Integration

### Python Example
```python
from src.commands import (
    CommandExecutor, 
    GenerateLearningPathRequest,
    UserProfile,
    Constraints
)

# Create executor
executor = CommandExecutor(
    llm_client=my_llm,
    graph_db=neo4j_db,
    embedder=sbert_embedder,
    optimizer=dijkstra_optimizer
)

# Create request
request = GenerateLearningPathRequest(
    user_profile=UserProfile(
        name="Alex",
        background="CS student",
        current_skills=["Python", "Statistics"],
        known_tools=["Jupyter"],
        experience_years=1
    ),
    target_role="ML Engineer",
    constraints=Constraints(
        time_horizon_months=12,
        hours_per_week=10,
        preferred_platforms=["Coursera", "edX"],
        budget="low",
        difficulty="beginner_to_intermediate"
    )
)

# Execute
response = executor.execute(request.to_dict())
print(response)
```

### API Example
```bash
curl -X POST http://localhost:8000/command/ \
  -H "Content-Type: application/json" \
  -d '{
    "command": "generate_learning_path",
    "user_profile": {...},
    "target_role": "Data Analyst",
    "constraints": {...}
  }'
```

---

## 📝 Command Checklist

- [x] Define 6 core commands
- [x] Create system prompts for each
- [x] Design JSON schemas
- [x] Create user-friendly templates
- [x] Provide backend integration examples
- [x] Document expected responses
- [x] Create UI examples

---

## 🚀 Next Steps

1. **Implement LLM Integration**: Connect to OpenAI/Claude API
2. **Build API Endpoints**: Expose commands via REST
3. **Create Dashboard UI**: Implement forms for each command
4. **Add Persistence**: Store paths and progress in database
5. **Test with Real Data**: Validate with actual course data

---

**Status**: ✅ Command system fully designed and documented
