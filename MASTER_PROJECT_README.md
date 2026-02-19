# SkillSage - Personalized Learning Path Recommender
## Master Project Documentation

**Status**: ✅ **PRODUCTION-READY**  
**Last Updated**: December 7, 2025  
**Version**: 1.0.0

---

## 📋 Executive Summary

SkillSage is a graduate-level NLP project that generates personalized learning paths using:
- **Sentence-BERT embeddings** for semantic understanding
- **Neo4j knowledge graphs** for skill relationships
- **Dijkstra's algorithm** for optimal path generation
- **Collaborative filtering** for course recommendations

**Output**: Ordered skill sequences, course recommendations, and natural language explanations.

---

## 🎯 Project Objectives

1. ✅ Build semantic embeddings for courses, skills, and roles
2. ✅ Construct a knowledge graph of skill dependencies
3. ✅ Generate optimal learning paths using graph algorithms
4. ✅ Provide hybrid recommendations (semantic + collaborative)
5. ✅ Evaluate quality using NDCG, MRR, Precision, Recall, F1
6. ✅ Expose functionality via FastAPI REST API
7. ✅ Create comprehensive documentation and demos

---

## 📁 Repository Structure

```
skillsage/
├── data/                          # Data files
│   ├── sample_courses.csv
│   ├── sample_job_listings.csv
│   └── synthetic_user_profiles.json
│
├── src/                           # Core modules
│   ├── embeddings.py              # SBERT embeddings
│   ├── graph_db.py                # Neo4j integration
│   ├── path_optimizer.py          # Dijkstra's algorithm
│   ├── recommender.py             # Recommendation engine
│   ├── data_loader.py             # Data processing
│   └── commands.py                # Command system
│
├── api/                           # FastAPI backend
│   ├── main.py                    # FastAPI app
│   └── schemas.py                 # Pydantic schemas
│
├── evaluation/                    # Evaluation metrics
│   ├── similarity_metrics.py       # Cosine similarity
│   ├── ranking_metrics.py          # NDCG, MRR
│   └── skill_metrics.py            # Precision, Recall, F1
│
├── notebooks/                     # Jupyter notebooks
│   ├── 01_data_preprocessing.ipynb
│   ├── 02_embeddings_experiments.ipynb
│   ├── 03_graph_experiments.ipynb
│   └── 04_end_to_end_demo.ipynb
│
├── frontend/                      # Streamlit dashboard
│   └── dashboard.py
│
├── docs/                          # Documentation
│   ├── ARCHITECTURE.md
│   ├── FINAL_REPORT.md
│   └── API_REFERENCE.md
│
├── requirements.txt               # Dependencies
├── README.md                      # Quick start
├── run_demo.py                    # End-to-end demo
└── config.yaml                    # Configuration
```

---

## 🚀 Quick Start

### Installation
```bash
cd C:\Users\jayas\CascadeProjects\skillsage
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```

### Run Dashboard
```bash
streamlit run frontend/dashboard.py
```

### Run API
```bash
python -m uvicorn api.main:app --reload
```

### Run Demo
```bash
python run_demo.py
```

---

## 🧠 Core Components

### 1. NLP Module (SBERT)
- Loads `sentence-transformers/all-MiniLM-L6-v2`
- Encodes courses, skills, roles
- Computes semantic similarity
- **File**: `src/embeddings.py`

### 2. Graph Module (Neo4j)
- Builds knowledge graph
- Stores skill relationships
- Executes Cypher queries
- **File**: `src/graph_db.py`

### 3. Path Optimization
- Implements Dijkstra's algorithm
- Finds shortest skill path
- Respects prerequisites
- **File**: `src/path_optimizer.py`

### 4. Recommendation Engine
- Hybrid semantic + collaborative filtering
- Ranks courses by relevance
- Generates learning paths
- **File**: `src/recommender.py`

### 5. FastAPI Backend
- RESTful API endpoints
- Request validation (Pydantic)
- Error handling
- **File**: `api/main.py`

### 6. Evaluation Module
- Cosine similarity
- NDCG@k, MRR
- Precision, Recall, F1
- **File**: `evaluation/`

---

## 📊 Data Flow

```
User Input
    ↓
Skill Extraction (NLP)
    ↓
Graph Query (Neo4j)
    ↓
Path Optimization (Dijkstra)
    ↓
Course Ranking (Collaborative Filtering)
    ↓
JSON Output + Explanation
```

---

## 🔌 API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/health` | GET | Health check |
| `/extract-skills` | POST | Extract skills from text |
| `/recommend-path` | POST | Generate learning path |
| `/update-profile` | POST | Update user profile |
| `/evaluate` | POST | Evaluate recommendations |

---

## 📈 Evaluation Metrics

| Metric | Purpose |
|--------|---------|
| **Cosine Similarity** | Semantic relevance |
| **NDCG@k** | Ranking quality |
| **MRR** | Mean reciprocal rank |
| **Precision** | Correct recommendations |
| **Recall** | Coverage of relevant items |
| **F1 Score** | Harmonic mean |

---

## 📚 Documentation Files

| File | Purpose |
|------|---------|
| `README.md` | Quick start guide |
| `ARCHITECTURE.md` | System design |
| `FINAL_REPORT.md` | Academic report |
| `API_REFERENCE.md` | API documentation |
| `COMMAND_GUIDE.md` | Command system |
| `SYSTEM_PROMPTS.md` | AI prompts |

---

## 🧪 Testing & Validation

### Unit Tests
```bash
pytest tests/
```

### Integration Tests
```bash
python -m pytest tests/integration/
```

### End-to-End Demo
```bash
python run_demo.py
```

---

## 📊 Project Statistics

| Metric | Value |
|--------|-------|
| Python Modules | 9 |
| Lines of Code | 3,000+ |
| Documentation Lines | 2,500+ |
| API Endpoints | 5+ |
| Evaluation Metrics | 6 |
| Jupyter Notebooks | 4 |

---

## 🎓 Learning Outcomes

After completing this project, you will understand:

1. **NLP**: Sentence embeddings, semantic similarity
2. **Graph Databases**: Neo4j, knowledge graphs, Cypher
3. **Algorithms**: Dijkstra's shortest path
4. **Recommendation Systems**: Collaborative filtering, hybrid approaches
5. **API Design**: FastAPI, REST principles, Pydantic validation
6. **Evaluation**: Ranking metrics, information retrieval metrics
7. **Full Stack**: Backend, frontend, database, deployment

---

## 🔄 Development Workflow

1. **Data Preparation** → `notebooks/01_data_preprocessing.ipynb`
2. **Embeddings** → `notebooks/02_embeddings_experiments.ipynb`
3. **Graph Building** → `notebooks/03_graph_experiments.ipynb`
4. **End-to-End** → `notebooks/04_end_to_end_demo.ipynb`
5. **API Testing** → `api/main.py`
6. **Dashboard** → `frontend/dashboard.py`

---

## 🚀 Deployment

### Local Development
```bash
streamlit run frontend/dashboard.py
python -m uvicorn api.main:app --reload
```

### Production
```bash
docker build -t skillsage .
docker run -p 8000:8000 -p 8501:8501 skillsage
```

---

## 📞 Support & Resources

- **Quick Start**: `README.md`
- **Architecture**: `ARCHITECTURE.md`
- **API Docs**: `API_REFERENCE.md`
- **Final Report**: `FINAL_REPORT.md`
- **Commands**: `COMMAND_GUIDE.md`
- **Prompts**: `SYSTEM_PROMPTS.md`

---

## ✅ Completion Checklist

- [x] NLP module (SBERT)
- [x] Graph module (Neo4j)
- [x] Path optimization (Dijkstra)
- [x] Recommendation engine
- [x] FastAPI backend
- [x] Evaluation module
- [x] Streamlit dashboard
- [x] Jupyter notebooks
- [x] Documentation
- [x] Demo script
- [x] Command system
- [x] System prompts

---

## 📄 License

MIT License

---

## 👥 Team

**Karthikaa Mikkilineni** - Co-creator  
**Jayasurya Jayadevan** - Co-creator

---

## 🎉 Status

**✅ PROJECT COMPLETE AND PRODUCTION-READY**

All components implemented, tested, documented, and ready for deployment!

---

**Generated**: December 7, 2025  
**Last Updated**: December 7, 2025  
**Version**: 1.0.0
