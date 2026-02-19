# SkillSage Architecture

## System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────┐
│                           USER INTERFACES                               │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  ┌──────────────────────────┐      ┌──────────────────────────┐        │
│  │   Streamlit Dashboard    │      │    FastAPI REST API      │        │
│  │  (Interactive UI)        │      │  (Programmatic Access)   │        │
│  │                          │      │                          │        │
│  │ • Overview Tab           │      │ • POST /generate-path/   │        │
│  │ • Path Generator         │      │ • GET /                  │        │
│  │ • Recommendations        │      │ • Swagger Docs           │        │
│  │ • Analytics              │      │                          │        │
│  └──────────────┬───────────┘      └──────────────┬───────────┘        │
│                 │                                 │                    │
└─────────────────┼─────────────────────────────────┼────────────────────┘
                  │                                 │
                  └─────────────────┬───────────────┘
                                    │
┌───────────────────────────────────┼────────────────────────────────────┐
│                      CORE ENGINE LAYER                                 │
├───────────────────────────────────┼────────────────────────────────────┤
│                                   ▼                                    │
│  ┌──────────────────────────────────────────────────────────────────┐ │
│  │                    REQUEST HANDLER                              │ │
│  │  (Routes requests to appropriate modules)                       │ │
│  └──────────────────────────────────────────────────────────────────┘ │
│                                   │                                    │
│           ┌───────────────────────┼───────────────────────┐            │
│           │                       │                       │            │
│           ▼                       ▼                       ▼            │
│  ┌─────────────────┐  ┌──────────────────┐  ┌──────────────────┐     │
│  │  DATA LOADER    │  │  EMBEDDINGS      │  │  RECOMMENDER     │     │
│  │                 │  │                  │  │                  │     │
│  │ • Load courses  │  │ • Sentence-BERT  │  │ • Collaborative  │     │
│  │ • Load learners │  │ • Course embeds  │  │ • Content-based  │     │
│  │ • Load jobs     │  │ • Skill embeds   │  │ • Hybrid         │     │
│  │ • Preprocess    │  │ • Similarity     │  │ • Scoring        │     │
│  │ • Normalize     │  │   search         │  │                  │     │
│  └────────┬────────┘  └────────┬─────────┘  └────────┬─────────┘     │
│           │                    │                     │                │
│           └────────────────────┼─────────────────────┘                │
│                                │                                      │
│                                ▼                                      │
│  ┌──────────────────────────────────────────────────────────────────┐ │
│  │            PATH OPTIMIZER (Dijkstra's Algorithm)                │ │
│  │                                                                  │ │
│  │ • Build skill graph        • Find optimal path                 │ │
│  │ • Identify prerequisites   • Sequence courses                  │ │
│  │ • Optimize by duration     • Calculate skill gaps              │ │
│  └──────────────────────────────────────────────────────────────────┘ │
│                                │                                      │
│                                ▼                                      │
│  ┌──────────────────────────────────────────────────────────────────┐ │
│  │              EVALUATION METRICS                                 │ │
│  │                                                                  │ │
│  │ • NDCG@k, MRR               • Path coherence                   │ │
│  │ • Precision, Recall, F1     • Path efficiency                  │ │
│  │ • Embedding similarity      • Skill coverage                   │ │
│  └──────────────────────────────────────────────────────────────────┘ │
│                                                                        │
└────────────────────────────────────────────────────────────────────────┘
                                   │
┌──────────────────────────────────┼──────────────────────────────────────┐
│                      DATA LAYER                                         │
├──────────────────────────────────┼──────────────────────────────────────┤
│                                  ▼                                      │
│  ┌────────────────────┐  ┌────────────────────┐  ┌────────────────────┐
│  │  COURSE DATA       │  │  EMBEDDINGS CACHE  │  │  NEO4J GRAPH DB    │
│  │                    │  │                    │  │  (Optional)        │
│  │ • Titles           │  │ • Course vectors   │  │                    │
│  │ • Descriptions     │  │ • Skill vectors    │  │ • Nodes: Course    │
│  │ • Ratings          │  │ • Job vectors      │  │ • Nodes: Skill     │
│  │ • Platforms        │  │ • Cached results   │  │ • Nodes: Learner   │
│  │ • Skills           │  │                    │  │ • Relationships    │
│  │ • Duration         │  │                    │  │                    │
│  └────────────────────┘  └────────────────────┘  └────────────────────┘
│                                                                        │
└────────────────────────────────────────────────────────────────────────┘
```

## Data Flow Diagram

```
INPUT
  │
  ├─ Current Skills
  ├─ Target Role/Skills
  ├─ Experience Level
  └─ Constraints (duration, etc.)
       │
       ▼
┌─────────────────────────────────┐
│   DATA PREPROCESSING            │
│ • Normalize skills              │
│ • Parse input                   │
│ • Validate data                 │
└──────────┬──────────────────────┘
           │
           ▼
┌─────────────────────────────────┐
│   SEMANTIC EMBEDDING            │
│ • Generate embeddings           │
│ • Compute similarities          │
│ • Find related skills           │
└──────────┬──────────────────────┘
           │
           ▼
┌─────────────────────────────────┐
│   RECOMMENDATION ENGINE         │
│ • Collaborative filtering       │
│ • Content-based filtering       │
│ • Hybrid scoring                │
└──────────┬──────────────────────┘
           │
           ▼
┌─────────────────────────────────┐
│   PATH OPTIMIZATION             │
│ • Build skill graph             │
│ • Apply Dijkstra's algorithm    │
│ • Sequence courses              │
│ • Identify gaps                 │
└──────────┬──────────────────────┘
           │
           ▼
┌─────────────────────────────────┐
│   EVALUATION                    │
│ • Calculate metrics             │
│ • Assess path quality           │
│ • Rank recommendations          │
└──────────┬──────────────────────┘
           │
           ▼
OUTPUT
  │
  ├─ Learning Path (courses)
  ├─ Estimated Duration
  ├─ Skill Gaps
  ├─ Quality Metrics
  └─ Alternative Paths
```

## Module Interaction Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                     APPLICATION LAYER                           │
│  (FastAPI / Streamlit)                                          │
└────────────────────────┬────────────────────────────────────────┘
                         │
        ┌────────────────┼────────────────┐
        │                │                │
        ▼                ▼                ▼
    ┌────────┐      ┌─────────┐      ┌──────────┐
    │ Data   │      │Embedding│      │Recomm.  │
    │Loader  │      │Engine   │      │Engine   │
    └────┬───┘      └────┬────┘      └────┬─────┘
         │               │                │
         └───────────────┼────────────────┘
                         │
                         ▼
                  ┌─────────────────┐
                  │ Path Optimizer  │
                  │ (Dijkstra)      │
                  └────────┬────────┘
                           │
                           ▼
                  ┌─────────────────┐
                  │ Evaluation      │
                  │ Metrics         │
                  └────────┬────────┘
                           │
                           ▼
                  ┌─────────────────┐
                  │ Response        │
                  │ Formatter       │
                  └─────────────────┘
```

## Algorithm Flow: Learning Path Generation

```
START
  │
  ▼
INPUT: current_skills, target_skills, max_duration
  │
  ▼
┌─────────────────────────────────────┐
│ Identify Missing Skills             │
│ missing = target - current          │
└────────┬────────────────────────────┘
         │
         ▼
    ┌─────────────────────────────────┐
    │ For each missing skill:          │
    │                                 │
    │ 1. Find courses teaching skill  │
    │ 2. Apply Dijkstra's algorithm   │
    │    - Start: target skill        │
    │    - Goal: current skills       │
    │    - Cost: skill similarity     │
    │ 3. Build path to skill          │
    │                                 │
    │ 4. Select best course           │
    │    - Highest rating             │
    │    - Shortest duration          │
    │                                 │
    │ 5. Add to learning path         │
    └────────┬────────────────────────┘
             │
             ▼
┌─────────────────────────────────────┐
│ Optimize Path                       │
│ • Remove duplicates                 │
│ • Reorder by prerequisites          │
│ • Calculate total duration          │
│ • Verify skill coverage             │
└────────┬────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────┐
│ Evaluate Path                       │
│ • Coherence score                   │
│ • Efficiency score                  │
│ • Coverage percentage               │
└────────┬────────────────────────────┘
         │
         ▼
OUTPUT: Optimized learning path with metrics
  │
  ▼
END
```

## Recommendation Engine Architecture

```
┌──────────────────────────────────────────────────────────┐
│              HYBRID RECOMMENDER                          │
└────────────────────┬─────────────────────────────────────┘
                     │
        ┌────────────┴────────────┐
        │                         │
        ▼                         ▼
┌──────────────────┐      ┌──────────────────┐
│ COLLABORATIVE    │      │ CONTENT-BASED    │
│ FILTERING        │      │ FILTERING        │
│                  │      │                  │
│ • User-item      │      │ • Embedding      │
│   matrix         │      │   similarity     │
│ • User sim.      │      │ • Skill-based    │
│ • Item sim.      │      │   matching       │
│ • Scores: 0.5    │      │ • Scores: 0.5    │
└────────┬─────────┘      └────────┬─────────┘
         │                         │
         └────────────┬────────────┘
                      │
                      ▼
         ┌────────────────────────┐
         │ SCORE AGGREGATION      │
         │ • Combine scores       │
         │ • Weight by importance │
         │ • Normalize results    │
         └────────────┬───────────┘
                      │
                      ▼
         ┌────────────────────────┐
         │ RANKING & FILTERING    │
         │ • Sort by score        │
         │ • Remove duplicates    │
         │ • Return top-k         │
         └────────────┬───────────┘
                      │
                      ▼
         FINAL RECOMMENDATIONS
```

## Technology Stack Layers

```
┌─────────────────────────────────────────────────────────┐
│ PRESENTATION LAYER                                      │
│ ┌──────────────────┐  ┌──────────────────┐             │
│ │ Streamlit        │  │ FastAPI          │             │
│ │ Dashboard        │  │ REST API         │             │
│ └──────────────────┘  └──────────────────┘             │
└─────────────────────────────────────────────────────────┘
                          │
┌─────────────────────────────────────────────────────────┐
│ APPLICATION LAYER                                       │
│ ┌──────────────────────────────────────────────────┐   │
│ │ SkillSage Core Modules                          │   │
│ │ • Data Loader    • Embeddings    • Recommender  │   │
│ │ • Path Optimizer • Evaluation    • Graph DB     │   │
│ └──────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────┘
                          │
┌─────────────────────────────────────────────────────────┐
│ ML/AI LAYER                                             │
│ ┌──────────────────┐  ┌──────────────────┐             │
│ │ Sentence-BERT    │  │ scikit-learn     │             │
│ │ Transformers     │  │ NumPy/Pandas     │             │
│ └──────────────────┘  └──────────────────┘             │
└─────────────────────────────────────────────────────────┘
                          │
┌─────────────────────────────────────────────────────────┐
│ DATA LAYER                                              │
│ ┌──────────────────┐  ┌──────────────────┐             │
│ │ Course Data      │  │ Neo4j Graph DB   │             │
│ │ CSV/JSON Files   │  │ (Optional)       │             │
│ └──────────────────┘  └──────────────────┘             │
└─────────────────────────────────────────────────────────┘
```

## Deployment Architecture

```
┌─────────────────────────────────────────────────────────┐
│              PRODUCTION DEPLOYMENT                      │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  ┌──────────────────────────────────────────────────┐  │
│  │         LOAD BALANCER (Nginx)                    │  │
│  └────────────────┬─────────────────────────────────┘  │
│                   │                                    │
│       ┌───────────┼───────────┐                        │
│       │           │           │                        │
│       ▼           ▼           ▼                        │
│  ┌────────┐  ┌────────┐  ┌────────┐                   │
│  │API     │  │API     │  │API     │                   │
│  │Server  │  │Server  │  │Server  │                   │
│  │(Inst.1)│  │(Inst.2)│  │(Inst.3)│                   │
│  └────┬───┘  └────┬───┘  └────┬───┘                   │
│       │           │           │                        │
│       └───────────┼───────────┘                        │
│                   │                                    │
│                   ▼                                    │
│  ┌──────────────────────────────────────────────────┐  │
│  │    SHARED CACHE (Redis)                          │  │
│  │    • Embeddings                                  │  │
│  │    • Recommendations                             │  │
│  └──────────────────────────────────────────────────┘  │
│                   │                                    │
│                   ▼                                    │
│  ┌──────────────────────────────────────────────────┐  │
│  │    DATABASE LAYER                                │  │
│  │  ┌──────────────┐  ┌──────────────┐             │  │
│  │  │ PostgreSQL   │  │ Neo4j        │             │  │
│  │  │ (Courses)    │  │ (Graphs)     │             │  │
│  │  └──────────────┘  └──────────────┘             │  │
│  └──────────────────────────────────────────────────┘  │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

---

## Key Design Decisions

1. **Modular Architecture**: Each component is independent and testable
2. **Semantic Embeddings**: Sentence-BERT for contextual understanding
3. **Dijkstra's Algorithm**: Optimal path finding with skill prerequisites
4. **Hybrid Recommendations**: Combines multiple approaches for robustness
5. **Evaluation Metrics**: Comprehensive assessment of quality
6. **Caching**: Embeddings cached for performance
7. **Optional Neo4j**: Graph features available but not required

---

## Scalability Considerations

- **Horizontal Scaling**: Multiple API instances behind load balancer
- **Caching Layer**: Redis for embeddings and recommendations
- **Batch Processing**: Handle multiple requests efficiently
- **Database Indexing**: Optimize Neo4j queries
- **Async Operations**: FastAPI async support for concurrency
