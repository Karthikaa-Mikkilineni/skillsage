# SkillSage Architecture

## System Overview

SkillSage is a modular NLP + ML system designed to provide personalized learning path recommendations. The architecture follows a layered approach with clear separation of concerns.

```
┌─────────────────────────────────────────────────────────────┐
│                    User Interface Layer                      │
│  ┌──────────────────┐              ┌──────────────────────┐ │
│  │   CLI Agent      │              │   FastAPI Server     │ │
│  │  (Interactive)   │              │   (REST API)         │ │
│  └──────────────────┘              └──────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                  Recommendation Engine                       │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  Learning Path Generator                             │   │
│  │  - Gap Analysis                                      │   │
│  │  - Path Planning                                     │   │
│  │  - Course Ranking                                    │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                    Processing Layer                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────┐   │
│  │ NLP Pipeline │  │ Graph Engine │  │ Course Repository│   │
│  │ - Embeddings │  │ - Skill Graph│  │ - Ranking       │   │
│  │ - Extraction │  │ - Path Plan  │  │ - Filtering     │   │
│  │ - Parsing    │  │              │  │                 │   │
│  └──────────────┘  └──────────────┘  └──────────────────┘   │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                     Data Layer                               │
│  ┌──────────────────┐              ┌──────────────────────┐ │
│  │  Job Roles CSV   │              │  Courses JSON/CSV    │ │
│  │  (40+ roles)     │              │  (40+ courses)       │ │
│  └──────────────────┘              └──────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

## Module Breakdown

### 1. NLP Module (`nlp/`)

**Purpose**: Natural language processing and understanding

**Components**:

- **embeddings.py**: Semantic embeddings using Sentence-BERT
  - `EmbeddingModel`: Wrapper for SBERT or TF-IDF fallback
  - `cosine_similarity()`: Vector similarity computation
  - `find_most_similar()`: Top-k retrieval

- **skill_extraction.py**: Skill identification and normalization
  - `SKILL_VOCABULARY`: 100+ skill definitions with aliases
  - `extract_skills()`: Pattern-based extraction
  - `normalize_skills()`: Canonical form conversion

- **resume_parser.py**: Resume document processing
  - `ResumeParser`: Section detection and extraction
  - Supports `.txt` and `.pdf` formats
  - Extracts: education, experience, skills, projects, certifications

- **role_processor.py**: Job role taxonomy management
  - `RoleProcessor`: Role loading and matching
  - Semantic similarity-based role finding
  - Skill requirement extraction from job descriptions

### 2. Courses Module (`courses/`)

**Purpose**: Course catalog management and ranking

**Components**:

- **course_preprocessor.py**: Dataset normalization
  - Converts raw JSON to unified CSV schema
  - Handles diverse field formats
  - Generates unique course IDs

- **course_repository.py**: Course storage and retrieval
  - `Course`: Data class for course representation
  - `CourseRepository`: In-memory course database
  - Ranking by skill relevance, rating, level
  - Filtering and search capabilities

### 3. Graph Module (`graph/`)

**Purpose**: Skill dependency management and path planning

**Components**:

- **build_graph.py**: Skill dependency graph
  - `SkillGraph`: NetworkX-based directed graph
  - Prerequisite relationships (e.g., Python → ML)
  - Nodes: skills, courses, roles
  - Edges: prerequisites, teaches, requires

- **path_planning.py**: Learning sequence generation
  - `compute_learning_sequence()`: BFS-based path finding
  - `topological_sort_skills()`: Dependency ordering
  - Difficulty estimation
  - Prerequisite identification

### 4. Recommender Module (`recommender/`)

**Purpose**: Core recommendation logic

**Components**:

- **gap_analysis.py**: Skill gap computation
  - `compute_skill_gap()`: Missing vs. overlap analysis
  - `estimate_learning_effort()`: Hours and difficulty estimation
  - Coverage percentage calculation

- **ranking.py**: Course ranking and scoring
  - Multi-factor scoring (relevance, rating, level)
  - Ranking metrics: NDCG@k, MRR, Precision, Recall
  - Diversity-aware selection

- **learning_path.py**: Main orchestration
  - `generate_learning_path()`: End-to-end pipeline
  - Integrates all components
  - Natural language explanation generation

### 5. Interaction Module (`interaction/`)

**Purpose**: User interface and interaction

**Components**:

- **cli_agent.py**: Interactive CLI
  - Conversational Q&A flow
  - Resume upload handling
  - Skill input collection
  - Results display with formatting

### 6. API Module (`api/`)

**Purpose**: REST API interface

**Components**:

- **schemas.py**: Pydantic request/response models
  - Type validation
  - API documentation
  - Example payloads

- **main.py**: FastAPI application
  - 8+ endpoints for different operations
  - CORS middleware
  - Error handling
  - Lazy component initialization

### 7. Evaluation Module (`evaluation/`)

**Purpose**: System performance assessment

**Components**:

- **ranking_metrics.py**: Ranking evaluation
  - NDCG@k, MRR, Precision@k, Recall@k, F1@k
  - Manual implementations (no external deps)

- **extraction_metrics.py**: Extraction evaluation
  - Precision, Recall, F1 for skill extraction
  - Exact match and Jaccard similarity

- **demo_evaluations.py**: Evaluation experiments
  - Skill extraction tests
  - Role matching tests
  - Course ranking tests

## Data Flow

### Learning Path Generation Flow

```
User Input
    ↓
[Resume Parsing] → Extract skills from resume
    ↓
[Skill Extraction] → Extract skills from free text
    ↓
[Skill Normalization] → Canonical skill forms
    ↓
[Role Matching] → Find closest job role
    ↓
[Gap Analysis] → Identify missing skills
    ↓
[Path Planning] → Generate skill sequence
    ↓
[Course Ranking] → Recommend courses per skill
    ↓
[Explanation] → Natural language summary
    ↓
Output (JSON + Text)
```

## Key Design Decisions

### 1. Modular Architecture
- Each component is independent and testable
- Clear interfaces between modules
- Easy to replace components (e.g., embeddings model)

### 2. No External Database
- All data loaded into memory
- Suitable for datasets up to ~10K items
- Fast inference (100-200ms)
- Easy deployment (no DB setup)

### 3. Semantic Similarity
- Sentence-BERT for role and course matching
- Handles synonyms and paraphrasing
- More robust than keyword matching

### 4. Graph-Based Planning
- Skill dependencies as directed graph
- Topological sorting for optimal sequence
- Extensible to complex prerequisite chains

### 5. Multi-Factor Ranking
- Combines relevance, rating, and level
- Customizable weights
- Diversity-aware selection

## Performance Characteristics

| Operation | Time | Memory |
|-----------|------|--------|
| Load roles | 500ms | 10MB |
| Load courses | 300ms | 50MB |
| Build embeddings | 2s | 100MB |
| Semantic similarity | 10ms | - |
| Generate path | 200ms | - |
| Rank courses | 50ms | - |

## Scalability Considerations

### Current Limits
- **Roles**: 40+ (tested)
- **Courses**: 40+ (tested)
- **Skills**: 100+ (vocabulary)
- **Users**: Single-threaded

### Scaling Strategies
1. **Database Backend**: PostgreSQL for persistent storage
2. **Caching**: Redis for embeddings and rankings
3. **Async Processing**: Celery for long-running tasks
4. **Distributed Embeddings**: Elasticsearch for semantic search
5. **Microservices**: Separate services per module

## Error Handling

- Graceful fallbacks (e.g., TF-IDF if SBERT fails)
- Validation at API boundaries
- Informative error messages
- Logging for debugging

## Security Considerations

- No authentication (demo mode)
- Input validation via Pydantic
- No sensitive data storage
- CORS enabled for development

## Testing Strategy

- Unit tests for each module
- Integration tests for pipelines
- Evaluation metrics for quality
- Demo scripts for end-to-end validation

## Future Architecture Improvements

1. **Caching Layer**: Redis for embeddings
2. **Database**: PostgreSQL for persistence
3. **Message Queue**: Celery for async tasks
4. **Monitoring**: Prometheus + Grafana
5. **Logging**: ELK stack
6. **CI/CD**: GitHub Actions
7. **Containerization**: Docker + Kubernetes
