# SkillSage - Personalized STEM Learning Path Recommender

A production-ready NLP + ML system that analyzes your background, identifies skill gaps, and recommends a personalized learning path to reach your target STEM job role.

## Features

- **Resume Parsing**: Automatically extract skills from your resume (.txt or .pdf)
- **Skill Gap Analysis**: Compare your current skills against target role requirements
- **Intelligent Role Matching**: Semantic matching to find the best job role for your goals
- **Personalized Learning Paths**: Get an ordered sequence of skills to learn
- **Course Recommendations**: Curated course suggestions from a large MOOC dataset
- **Interactive CLI**: Conversational interface for easy interaction
- **REST API**: FastAPI endpoints for programmatic access
- **Comprehensive Evaluation**: Built-in metrics for skill extraction and ranking

## Quick Start

### Installation

```bash
# Navigate to the project
cd skillsage

# Install dependencies
pip install -r requirements.txt

# Download spaCy model (optional, for advanced NLP)
python -m spacy download en_core_web_sm
```

### Running the CLI Demo

```bash
python run_demo_cli.py
```

This will:
1. Preprocess the course dataset (if needed)
2. Load job roles and course catalog
3. Start an interactive session where you can:
   - Provide your resume or background
   - List your current skills
   - Specify your target job role
   - Receive personalized learning path recommendations

### Running the API Server

```bash
python run_demo_api.py
```

The API will start on `http://localhost:8000` with:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Example API Usage

```bash
# Generate learning path
curl -X POST "http://localhost:8000/recommend_path" \
  -H "Content-Type: application/json" \
  -d '{
    "target_role": "Machine Learning Engineer",
    "free_text_profile": "I have 2 years of Python experience",
    "extra_skills": ["Python", "SQL"]
  }'

# Extract skills from text
curl -X POST "http://localhost:8000/extract_skills" \
  -H "Content-Type: application/json" \
  -d '{"text": "I know Python, TensorFlow, and machine learning"}'

# Get available roles
curl "http://localhost:8000/roles"

# Search courses by skill
curl "http://localhost:8000/courses/search?skill=Python&top_k=5"
```

## Project Structure

```
skillsage/
├── data/
│   ├── job_title_des.csv              # 40+ STEM job roles with descriptions
│   ├── courses_raw/
│   │   └── combined_dataset.json      # 40+ MOOC courses from Coursera/edX
│   ├── courses_normalized.csv         # Generated unified course catalog
│   └── resume_examples/               # Sample resumes for testing
│
├── nlp/
│   ├── embeddings.py                  # SBERT embeddings & cosine similarity
│   ├── skill_extraction.py            # Skill extraction & normalization
│   ├── resume_parser.py               # Resume parsing (.txt/.pdf)
│   └── role_processor.py              # Job role taxonomy & matching
│
├── courses/
│   ├── course_preprocessor.py         # Dataset normalization
│   └── course_repository.py           # Course loading & ranking
│
├── graph/
│   ├── build_graph.py                 # Skill dependency graph
│   └── path_planning.py               # Learning path generation
│
├── recommender/
│   ├── gap_analysis.py                # Skill gap computation
│   ├── ranking.py                     # Course ranking & scoring
│   └── learning_path.py               # Main recommendation pipeline
│
├── interaction/
│   └── cli_agent.py                   # Interactive CLI interface
│
├── api/
│   ├── schemas.py                     # Pydantic request/response models
│   └── main.py                        # FastAPI application
│
├── evaluation/
│   ├── ranking_metrics.py             # NDCG@k, MRR, Precision, Recall
│   ├── extraction_metrics.py          # Precision, Recall, F1 for extraction
│   └── demo_evaluations.py            # Evaluation experiments
│
├── run_demo_cli.py                    # CLI entry point
├── run_demo_api.py                    # API server entry point
├── requirements.txt                   # Python dependencies
└── README.md                          # This file
```

## Key Components

### 1. NLP Pipeline

- **Embeddings**: Sentence-BERT for semantic similarity
- **Skill Extraction**: Vocabulary-based + regex pattern matching
- **Resume Parsing**: Section-based extraction with skill normalization
- **Role Matching**: Semantic similarity between user input and job titles

### 2. Course Management

- **Preprocessing**: Normalize diverse MOOC datasets into unified schema
- **Repository**: Efficient loading and searching of 40+ courses
- **Ranking**: Multi-factor ranking (relevance, rating, level)

### 3. Graph & Path Planning

- **Skill Graph**: Directed graph of skill dependencies
- **Path Planning**: Topological sorting for optimal learning sequence
- **Difficulty Estimation**: Effort and complexity assessment

### 4. Recommendation Engine

- **Gap Analysis**: Identify missing skills
- **Learning Path**: Generate ordered skill sequence
- **Course Selection**: Rank and recommend relevant courses
- **Natural Language Explanation**: Human-readable recommendations

## Data

### Job Roles Dataset
- **Source**: `data/job_title_des.csv`
- **Format**: CSV with job_title and job_description
- **Size**: 40+ STEM job roles
- **Roles Include**: ML Engineer, Data Scientist, DevOps Engineer, Full Stack Developer, etc.

### Courses Dataset
- **Source**: `data/courses_raw/combined_dataset.json`
- **Format**: JSON with course metadata
- **Size**: 40+ MOOC courses
- **Providers**: Coursera, edX, etc.
- **Fields**: title, description, skills, rating, level, duration, provider, url

## API Endpoints

### POST `/recommend_path`
Generate personalized learning path

### POST `/extract_skills`
Extract skills from text

### POST `/gap_analysis`
Analyze skill gaps

### GET `/roles`
List all available roles

### GET `/roles/{role_name}`
Get role details

### GET `/courses/search`
Search courses by skill

### GET `/stats`
Get system statistics

## Evaluation

Run evaluation tests:

```bash
python -m evaluation.demo_evaluations
```

This evaluates:
- Skill extraction (Precision, Recall, F1)
- Role matching (Accuracy)
- Course ranking (Relevance)

## Technologies Used

- **NLP**: Sentence-Transformers, spaCy, NLTK
- **ML**: scikit-learn, NumPy, Pandas
- **Graph**: NetworkX
- **API**: FastAPI, Uvicorn
- **Data**: CSV, JSON, PDF parsing
- **Evaluation**: Custom metrics

## Limitations & Future Work

### Current Limitations
- Course dataset is limited (40+ courses) - production system would have 1000s
- Resume parsing is heuristic-based (section detection)
- Skill graph has hardcoded prerequisites
- No user feedback loop for continuous improvement

### Future Enhancements
- Integrate with real MOOC APIs (Coursera, edX, Udacity)
- Machine learning-based resume parsing
- Dynamic skill graph learning from data
- User feedback and personalization
- Progress tracking and adaptive recommendations
- Multi-language support
- Certification recommendations
- Peer learning community features

## Performance Notes

- **Embeddings**: Uses lightweight MiniLM model (~22MB)
- **Inference**: ~100-200ms per recommendation
- **Memory**: ~500MB for full system
- **Scalability**: Can handle 1000s of courses and roles

## License

MIT License

---

**Built with ❤️ for STEM learners everywhere**
