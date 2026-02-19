"""
Skill extraction and normalization module.

Provides functions to extract skills from text and normalize them to canonical forms.
"""

import re
from typing import List, Set, Dict
from collections import defaultdict


# Comprehensive STEM skill vocabulary
SKILL_VOCABULARY = {
    # Programming Languages
    "python": ["python", "py", "python3", "python 3"],
    "java": ["java"],
    "javascript": ["javascript", "js", "node.js", "nodejs"],
    "cpp": ["c++", "cpp", "c plus plus"],
    "csharp": ["c#", "csharp", "c sharp"],
    "r": ["r programming", "r language"],
    "go": ["golang", "go"],
    "rust": ["rust"],
    "kotlin": ["kotlin"],
    "swift": ["swift"],
    "php": ["php"],
    "ruby": ["ruby"],
    "scala": ["scala"],
    "matlab": ["matlab"],
    "sql": ["sql", "t-sql", "plsql"],
    
    # Web Development
    "html": ["html", "html5"],
    "css": ["css", "css3"],
    "react": ["react", "reactjs"],
    "vue": ["vue", "vuejs"],
    "angular": ["angular", "angularjs"],
    "nodejs": ["node.js", "nodejs", "node"],
    "express": ["express", "expressjs"],
    "django": ["django"],
    "flask": ["flask"],
    "fastapi": ["fastapi", "fast api"],
    
    # Machine Learning & AI
    "machine learning": ["machine learning", "ml"],
    "deep learning": ["deep learning", "neural networks"],
    "tensorflow": ["tensorflow", "tf"],
    "pytorch": ["pytorch"],
    "keras": ["keras"],
    "scikit-learn": ["scikit-learn", "sklearn"],
    "nlp": ["nlp", "natural language processing"],
    "computer vision": ["computer vision", "cv"],
    "cnn": ["cnn", "convolutional neural network"],
    "rnn": ["rnn", "recurrent neural network"],
    "lstm": ["lstm", "long short-term memory"],
    "transformer": ["transformer", "transformers"],
    "bert": ["bert"],
    "gpt": ["gpt"],
    "reinforcement learning": ["reinforcement learning", "rl"],
    
    # Data Tools & Libraries
    "pandas": ["pandas"],
    "numpy": ["numpy"],
    "matplotlib": ["matplotlib"],
    "plotly": ["plotly"],
    "seaborn": ["seaborn"],
    "scipy": ["scipy"],
    "spacy": ["spacy"],
    "nltk": ["nltk"],
    
    # Databases
    "postgresql": ["postgresql", "postgres"],
    "mysql": ["mysql"],
    "mongodb": ["mongodb", "mongo"],
    "redis": ["redis"],
    "elasticsearch": ["elasticsearch"],
    "cassandra": ["cassandra"],
    "dynamodb": ["dynamodb"],
    "oracle": ["oracle"],
    
    # Cloud & DevOps
    "aws": ["aws", "amazon web services"],
    "gcp": ["gcp", "google cloud", "google cloud platform"],
    "azure": ["azure", "microsoft azure"],
    "docker": ["docker"],
    "kubernetes": ["kubernetes", "k8s"],
    "jenkins": ["jenkins"],
    "gitlab": ["gitlab"],
    "github": ["github"],
    "git": ["git"],
    "terraform": ["terraform"],
    "ansible": ["ansible"],
    "ci/cd": ["ci/cd", "continuous integration", "continuous deployment"],
    
    # Data & Analytics
    "tableau": ["tableau"],
    "power bi": ["power bi", "powerbi"],
    "looker": ["looker"],
    "apache spark": ["apache spark", "spark"],
    "hadoop": ["hadoop"],
    "hive": ["hive"],
    "kafka": ["kafka"],
    "etl": ["etl"],
    "data warehouse": ["data warehouse", "data warehousing"],
    
    # Security & Networking
    "cybersecurity": ["cybersecurity", "cyber security"],
    "cryptography": ["cryptography"],
    "network security": ["network security"],
    "authentication": ["authentication", "oauth"],
    "encryption": ["encryption"],
    "ssl/tls": ["ssl", "tls"],
    
    # Software Engineering
    "git": ["git", "version control"],
    "agile": ["agile", "scrum"],
    "testing": ["testing", "unit testing", "integration testing"],
    "rest api": ["rest", "rest api"],
    "graphql": ["graphql"],
    "microservices": ["microservices"],
    "design patterns": ["design patterns"],
    
    # Other Tools
    "linux": ["linux", "unix"],
    "windows": ["windows"],
    "macos": ["macos", "mac os"],
    "vim": ["vim"],
    "vscode": ["vscode", "visual studio code"],
    "jupyter": ["jupyter", "jupyter notebook"],
    "anaconda": ["anaconda"],
    "pip": ["pip"],
    "npm": ["npm"],
    "gradle": ["gradle"],
    "maven": ["maven"],
    
    # Game Development
    "unity": ["unity", "unity3d", "unity engine"],
    "unreal engine": ["unreal engine", "unreal", "ue4", "ue5"],
    "game development": ["game development", "game dev", "gamedev"],
    "game design": ["game design"],
    "3d graphics": ["3d graphics", "3d rendering", "graphics programming"],
    "game physics": ["game physics", "physics engine", "physics programming"],
    "gameplay programming": ["gameplay programming", "gameplay"],
    "opengl": ["opengl"],
    "directx": ["directx", "direct3d"],
    "vulkan": ["vulkan"],
    "shader programming": ["shader", "shaders", "shader programming", "hlsl", "glsl"],
    "blender": ["blender"],
    "maya": ["maya"],
    "3ds max": ["3ds max"],
    "godot": ["godot"],
    "blueprints": ["blueprints", "visual scripting"],
    
    # Mobile Development
    "ios development": ["ios development", "ios"],
    "android development": ["android development", "android"],
    "react native": ["react native"],
    "flutter": ["flutter"],
    "dart": ["dart"],
    "swiftui": ["swiftui"],
    "uikit": ["uikit"],
    
    # AR/VR
    "ar": ["ar", "augmented reality", "arkit", "arcore"],
    "vr": ["vr", "virtual reality"],
    "xr": ["xr", "extended reality", "mixed reality"],
    
    # Additional Programming
    "typescript": ["typescript", "ts"],
    "assembly": ["assembly", "asm"],
    "lua": ["lua"],
    "haskell": ["haskell"],
    "elixir": ["elixir"],
    "clojure": ["clojure"],
    
    # Additional Frameworks
    "spring": ["spring", "spring boot"],
    "laravel": ["laravel"],
    "rails": ["rails", "ruby on rails"],
    "nextjs": ["next.js", "nextjs"],
    "nuxtjs": ["nuxt.js", "nuxtjs"],
    "svelte": ["svelte"],
    "tailwind": ["tailwind", "tailwindcss"],
    
    # Data Science & ML Additional
    "xgboost": ["xgboost"],
    "lightgbm": ["lightgbm"],
    "catboost": ["catboost"],
    "huggingface": ["hugging face", "huggingface"],
    "langchain": ["langchain"],
    "llm": ["llm", "large language model"],
    "rag": ["rag", "retrieval augmented generation"],
    "mlops": ["mlops"],
    "mlflow": ["mlflow"],
    "kubeflow": ["kubeflow"],
    "airflow": ["airflow", "apache airflow"],
    "dbt": ["dbt"],
    "snowflake": ["snowflake"],
    "databricks": ["databricks"],
    "bigquery": ["bigquery", "big query"],
    "redshift": ["redshift"],
    
    # Additional DevOps & Cloud
    "prometheus": ["prometheus"],
    "grafana": ["grafana"],
    "elk": ["elk", "elk stack"],
    "splunk": ["splunk"],
    "datadog": ["datadog"],
    "argocd": ["argocd", "argo cd"],
    "helm": ["helm"],
    "istio": ["istio"],
    "serverless": ["serverless"],
    "lambda": ["lambda", "aws lambda"],
    
    # Soft Skills & Methodologies
    "problem solving": ["problem solving"],
    "communication": ["communication"],
    "leadership": ["leadership"],
    "teamwork": ["teamwork", "collaboration"],
    "project management": ["project management"],
    "scrum": ["scrum"],
    "kanban": ["kanban"],
}

# Create reverse mapping for faster lookup
SKILL_ALIASES: Dict[str, str] = {}
for canonical, aliases in SKILL_VOCABULARY.items():
    for alias in aliases:
        SKILL_ALIASES[alias.lower()] = canonical


def extract_skills(text: str) -> List[str]:
    """
    Extract skills from text using pattern matching and vocabulary lookup.
    
    Args:
        text: Input text to extract skills from
        
    Returns:
        List of extracted skills (not normalized)
    """
    if not text:
        return []
    
    text_lower = text.lower()
    extracted = set()
    
    # Special handling for skills with special characters (C#, C++, etc.)
    special_skills = {
        'c#': 'csharp',
        'c++': 'cpp',
        'c sharp': 'csharp',
        'c plus plus': 'cpp',
        '.net': 'dotnet',
        'node.js': 'nodejs',
        'vue.js': 'vue',
        'react.js': 'react',
        'next.js': 'nextjs',
        'nuxt.js': 'nuxtjs',
    }
    
    for pattern, canonical in special_skills.items():
        if pattern in text_lower:
            extracted.add(canonical)
    
    # Look for exact matches in vocabulary
    for alias, canonical in SKILL_ALIASES.items():
        # Skip special characters that we already handled
        if any(c in alias for c in ['#', '+', '.']):
            continue
        # Use word boundaries to avoid partial matches
        pattern = r'\b' + re.escape(alias) + r'\b'
        if re.search(pattern, text_lower):
            extracted.add(canonical)
    
    return list(extracted)


def normalize_skills(skills: List[str]) -> List[str]:
    """
    Normalize a list of skills to canonical forms.
    
    Args:
        skills: List of skill names (may be in various formats)
        
    Returns:
        List of normalized skill names
    """
    normalized = set()
    
    for skill in skills:
        if not skill:
            continue
        
        skill_lower = skill.lower().strip()
        
        # Direct lookup in aliases
        if skill_lower in SKILL_ALIASES:
            normalized.add(SKILL_ALIASES[skill_lower])
        # Check if it's already a canonical form
        elif skill_lower in SKILL_VOCABULARY:
            normalized.add(skill_lower)
        # Try fuzzy matching for close matches
        else:
            # Simple fuzzy: check if skill contains any alias
            for alias, canonical in SKILL_ALIASES.items():
                if alias in skill_lower or skill_lower in alias:
                    normalized.add(canonical)
                    break
            else:
                # If no match found, keep original (lowercased)
                normalized.add(skill_lower)
    
    return sorted(list(normalized))


def extract_and_normalize_skills(text: str) -> List[str]:
    """
    Extract and normalize skills from text in one step.
    
    Args:
        text: Input text
        
    Returns:
        List of normalized skills
    """
    extracted = extract_skills(text)
    return normalize_skills(extracted)


def get_skill_vocabulary() -> Dict[str, List[str]]:
    """
    Get the complete skill vocabulary.
    
    Returns:
        Dictionary mapping canonical skill names to their aliases
    """
    return SKILL_VOCABULARY.copy()


def get_skill_categories() -> Dict[str, List[str]]:
    """
    Get skills organized by category.
    
    Returns:
        Dictionary mapping categories to lists of canonical skill names
    """
    categories = defaultdict(list)
    
    # Manually categorize skills
    categories["Programming Languages"] = [
        "python", "java", "javascript", "cpp", "csharp", "r", "go", "rust",
        "kotlin", "swift", "php", "ruby", "scala", "matlab", "sql"
    ]
    
    categories["Web Development"] = [
        "html", "css", "react", "vue", "angular", "nodejs", "express",
        "django", "flask", "fastapi", "rest api", "graphql"
    ]
    
    categories["Machine Learning & AI"] = [
        "machine learning", "deep learning", "tensorflow", "pytorch", "keras",
        "scikit-learn", "nlp", "computer vision", "cnn", "rnn", "lstm",
        "transformer", "bert", "gpt", "reinforcement learning"
    ]
    
    categories["Data Tools"] = [
        "pandas", "numpy", "matplotlib", "plotly", "seaborn", "scipy",
        "spacy", "nltk"
    ]
    
    categories["Databases"] = [
        "postgresql", "mysql", "mongodb", "redis", "elasticsearch",
        "cassandra", "dynamodb", "oracle"
    ]
    
    categories["Cloud & DevOps"] = [
        "aws", "gcp", "azure", "docker", "kubernetes", "jenkins", "gitlab",
        "github", "git", "terraform", "ansible", "ci/cd"
    ]
    
    categories["Data & Analytics"] = [
        "tableau", "power bi", "looker", "apache spark", "hadoop", "hive",
        "kafka", "etl", "data warehouse"
    ]
    
    categories["Security"] = [
        "cybersecurity", "cryptography", "network security", "authentication",
        "encryption", "ssl/tls"
    ]
    
    categories["Tools & Platforms"] = [
        "linux", "windows", "macos", "vim", "vscode", "jupyter", "anaconda",
        "pip", "npm", "gradle", "maven"
    ]
    
    return dict(categories)
