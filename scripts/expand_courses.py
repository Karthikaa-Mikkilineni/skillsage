"""Script to expand the courses dataset to 200 courses."""
import json
from pathlib import Path

# Additional courses to add
additional_courses = [
    {"course_name": "Flutter App Development", "skills": "Flutter,Dart,Mobile Development,Cross-Platform", "level": "Intermediate", "rating": 4.6, "provider": "Coursera", "organization": "Google", "subject": "Mobile Development"},
    {"course_name": "React Native Development", "skills": "React Native,JavaScript,Mobile Development,Cross-Platform", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Meta", "subject": "Mobile Development"},
    {"course_name": "DevOps Fundamentals", "skills": "DevOps,CI/CD,Automation,Infrastructure", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "IBM", "subject": "DevOps"},
    {"course_name": "Jenkins for CI/CD", "skills": "Jenkins,CI/CD,DevOps,Automation", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "CloudBees", "subject": "DevOps"},
    {"course_name": "Terraform Infrastructure as Code", "skills": "Terraform,Infrastructure as Code,DevOps,Cloud", "level": "Intermediate", "rating": 4.6, "provider": "Coursera", "organization": "HashiCorp", "subject": "DevOps"},
    {"course_name": "Ansible Automation", "skills": "Ansible,Configuration Management,DevOps,Automation", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Red Hat", "subject": "DevOps"},
    {"course_name": "Prometheus and Grafana Monitoring", "skills": "Prometheus,Grafana,Monitoring,Observability,DevOps", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Linux Foundation", "subject": "DevOps"},
    {"course_name": "Linux System Administration", "skills": "Linux,System Administration,Shell,Networking", "level": "Intermediate", "rating": 4.6, "provider": "Coursera", "organization": "Linux Foundation", "subject": "Systems"},
    {"course_name": "Bash Scripting", "skills": "Bash,Shell Scripting,Linux,Automation", "level": "Beginner", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Systems"},
    {"course_name": "Computer Networking Fundamentals", "skills": "Networking,TCP/IP,Routing,Network Security", "level": "Beginner", "rating": 4.6, "provider": "Coursera", "organization": "Cisco", "subject": "Networking"},
    {"course_name": "Ethical Hacking", "skills": "Ethical Hacking,Penetration Testing,Security,Cybersecurity", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "EC-Council", "subject": "Security"},
    {"course_name": "Cloud Security", "skills": "Cloud Security,IAM,Encryption,Compliance", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "ISC2", "subject": "Security"},
    {"course_name": "PostgreSQL Database Administration", "skills": "PostgreSQL,Database,SQL,Database Administration", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Coursera", "subject": "Database"},
    {"course_name": "Redis for Developers", "skills": "Redis,Caching,NoSQL,Database", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "Redis Labs", "subject": "Database"},
    {"course_name": "Elasticsearch Fundamentals", "skills": "Elasticsearch,Search,Analytics,ELK Stack", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Elastic", "subject": "Database"},
    {"course_name": "Apache Kafka", "skills": "Kafka,Event Streaming,Distributed Systems,Big Data", "level": "Intermediate", "rating": 4.6, "provider": "Coursera", "organization": "Confluent", "subject": "Big Data"},
    {"course_name": "Apache Airflow for Data Pipelines", "skills": "Airflow,Data Pipelines,ETL,Python", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Astronomer", "subject": "Data Engineering"},
    {"course_name": "dbt for Data Transformation", "skills": "dbt,SQL,Data Transformation,Analytics Engineering", "level": "Intermediate", "rating": 4.6, "provider": "Coursera", "organization": "dbt Labs", "subject": "Data Engineering"},
    {"course_name": "Snowflake Data Warehouse", "skills": "Snowflake,Data Warehouse,SQL,Cloud", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Snowflake", "subject": "Data Engineering"},
    {"course_name": "Power BI for Business Intelligence", "skills": "Power BI,Data Visualization,Business Intelligence,DAX", "level": "Beginner", "rating": 4.5, "provider": "Coursera", "organization": "Microsoft", "subject": "Business Intelligence"},
    {"course_name": "Looker for Data Analytics", "skills": "Looker,LookML,Data Analytics,Business Intelligence", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "Google", "subject": "Business Intelligence"},
    {"course_name": "Advanced Excel", "skills": "Excel,Data Analysis,Spreadsheets,VBA", "level": "Intermediate", "rating": 4.6, "provider": "Coursera", "organization": "Microsoft", "subject": "Business Intelligence"},
    {"course_name": "R Programming", "skills": "R,Programming,Statistics,Data Analysis", "level": "Beginner", "rating": 4.6, "provider": "Coursera", "organization": "Johns Hopkins University", "subject": "Data Science"},
    {"course_name": "Data Cleaning and Preprocessing", "skills": "Data Cleaning,Data Preprocessing,Python,Pandas", "level": "Beginner", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Data Science"},
    {"course_name": "Feature Engineering for ML", "skills": "Feature Engineering,Machine Learning,Python,Data Science", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Google", "subject": "Machine Learning"},
    {"course_name": "ML Model Deployment", "skills": "Model Deployment,MLOps,Docker,Flask", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Machine Learning"},
    {"course_name": "MLflow for ML Lifecycle", "skills": "MLflow,MLOps,Machine Learning,Model Management", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Databricks", "subject": "Machine Learning"},
    {"course_name": "Hugging Face Transformers", "skills": "Transformers,Hugging Face,NLP,Deep Learning", "level": "Intermediate", "rating": 4.7, "provider": "Coursera", "organization": "Hugging Face", "subject": "Natural Language Processing"},
    {"course_name": "BERT for NLP", "skills": "BERT,NLP,Transformers,Deep Learning", "level": "Advanced", "rating": 4.6, "provider": "Coursera", "organization": "Coursera", "subject": "Natural Language Processing"},
    {"course_name": "Large Language Models and GPT", "skills": "LLM,GPT,NLP,AI,Prompt Engineering", "level": "Intermediate", "rating": 4.8, "provider": "Coursera", "organization": "OpenAI", "subject": "Natural Language Processing"},
    {"course_name": "LangChain for LLM Applications", "skills": "LangChain,LLM,Python,AI Applications", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Coursera", "subject": "Natural Language Processing"},
    {"course_name": "Object Detection with Deep Learning", "skills": "Object Detection,Computer Vision,Deep Learning,YOLO", "level": "Advanced", "rating": 4.5, "provider": "Coursera", "organization": "Coursera", "subject": "Computer Vision"},
    {"course_name": "Image Segmentation", "skills": "Image Segmentation,Computer Vision,Deep Learning,U-Net", "level": "Advanced", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Computer Vision"},
    {"course_name": "Generative AI Fundamentals", "skills": "Generative AI,GANs,Deep Learning,AI", "level": "Intermediate", "rating": 4.7, "provider": "Coursera", "organization": "Google", "subject": "Artificial Intelligence"},
    {"course_name": "Stable Diffusion for Image Generation", "skills": "Stable Diffusion,Generative AI,Image Generation,Deep Learning", "level": "Intermediate", "rating": 4.6, "provider": "Coursera", "organization": "Coursera", "subject": "Artificial Intelligence"},
    {"course_name": "Robotics Fundamentals", "skills": "Robotics,Control Systems,Kinematics,Python", "level": "Intermediate", "rating": 4.6, "provider": "Coursera", "organization": "University of Pennsylvania", "subject": "Robotics"},
    {"course_name": "ROS Robot Operating System", "skills": "ROS,Robotics,Python,Linux", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Robotics"},
    {"course_name": "IoT Fundamentals", "skills": "IoT,Sensors,Networking,Embedded Systems", "level": "Beginner", "rating": 4.4, "provider": "Coursera", "organization": "Cisco", "subject": "IoT"},
    {"course_name": "Arduino Programming", "skills": "Arduino,Embedded Systems,C++,Electronics", "level": "Beginner", "rating": 4.5, "provider": "Coursera", "organization": "Coursera", "subject": "IoT"},
    {"course_name": "Raspberry Pi Projects", "skills": "Raspberry Pi,Python,IoT,Linux", "level": "Beginner", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "IoT"},
    {"course_name": "Blockchain Basics", "skills": "Blockchain,Cryptography,Distributed Systems", "level": "Beginner", "rating": 4.5, "provider": "Coursera", "organization": "University at Buffalo", "subject": "Blockchain"},
    {"course_name": "Solidity Smart Contracts", "skills": "Solidity,Smart Contracts,Ethereum,Blockchain", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Blockchain"},
    {"course_name": "Web3 Development", "skills": "Web3,Blockchain,JavaScript,Ethereum", "level": "Intermediate", "rating": 4.3, "provider": "Coursera", "organization": "Coursera", "subject": "Blockchain"},
    {"course_name": "Unity Game Development", "skills": "Unity,C#,Game Development,3D Graphics", "level": "Beginner", "rating": 4.6, "provider": "Coursera", "organization": "Unity", "subject": "Game Development"},
    {"course_name": "Unreal Engine Development", "skills": "Unreal Engine,C++,Game Development,Blueprints", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Epic Games", "subject": "Game Development"},
    {"course_name": "VR Development", "skills": "VR,Virtual Reality,Unity,3D Development", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Game Development"},
    {"course_name": "AR Development with ARKit and ARCore", "skills": "AR,Augmented Reality,ARKit,ARCore", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Game Development"},
    {"course_name": "Figma for UI/UX Design", "skills": "Figma,UI Design,UX Design,Prototyping", "level": "Beginner", "rating": 4.7, "provider": "Coursera", "organization": "Google", "subject": "Design"},
    {"course_name": "UX Research Methods", "skills": "UX Research,User Testing,Design Research,UX", "level": "Beginner", "rating": 4.6, "provider": "Coursera", "organization": "Google", "subject": "Design"},
    {"course_name": "Design Systems", "skills": "Design Systems,UI Design,Component Design,Figma", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Coursera", "subject": "Design"},
    {"course_name": "Accessible Design", "skills": "Accessibility,WCAG,Inclusive Design,UX", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Coursera", "subject": "Design"},
    {"course_name": "TypeScript Fundamentals", "skills": "TypeScript,JavaScript,Programming,Web Development", "level": "Intermediate", "rating": 4.6, "provider": "Coursera", "organization": "Microsoft", "subject": "Programming"},
    {"course_name": "Go Programming", "skills": "Go,Golang,Programming,Concurrency", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Google", "subject": "Programming"},
    {"course_name": "Rust Programming", "skills": "Rust,Systems Programming,Memory Safety,Programming", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Coursera", "subject": "Programming"},
    {"course_name": "Scala Programming", "skills": "Scala,Functional Programming,JVM,Programming", "level": "Intermediate", "rating": 4.7, "provider": "Coursera", "organization": "EPFL", "subject": "Programming"},
    {"course_name": "Spring Boot Development", "skills": "Spring Boot,Java,Backend,REST APIs", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "VMware", "subject": "Web Development"},
    {"course_name": "Django Web Development", "skills": "Django,Python,Web Development,Backend", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Coursera", "subject": "Web Development"},
    {"course_name": "FastAPI Development", "skills": "FastAPI,Python,REST APIs,Backend", "level": "Intermediate", "rating": 4.6, "provider": "Coursera", "organization": "Coursera", "subject": "Web Development"},
    {"course_name": "Next.js Development", "skills": "Next.js,React,JavaScript,Web Development", "level": "Intermediate", "rating": 4.6, "provider": "Coursera", "organization": "Vercel", "subject": "Web Development"},
    {"course_name": "Vue.js Development", "skills": "Vue.js,JavaScript,Frontend,Web Development", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Coursera", "subject": "Web Development"},
    {"course_name": "Angular Development", "skills": "Angular,TypeScript,Frontend,Web Development", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Google", "subject": "Web Development"},
    {"course_name": "Svelte Development", "skills": "Svelte,JavaScript,Frontend,Web Development", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Coursera", "subject": "Web Development"},
    {"course_name": "Tailwind CSS", "skills": "Tailwind CSS,CSS,Frontend,Web Development", "level": "Beginner", "rating": 4.5, "provider": "Coursera", "organization": "Coursera", "subject": "Web Development"},
    {"course_name": "Jest Testing Framework", "skills": "Jest,Testing,JavaScript,TDD", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Software Engineering"},
    {"course_name": "Cypress E2E Testing", "skills": "Cypress,E2E Testing,JavaScript,Test Automation", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Coursera", "subject": "Software Engineering"},
    {"course_name": "Selenium WebDriver", "skills": "Selenium,Test Automation,Python,Java", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Software Engineering"},
    {"course_name": "Clean Code Principles", "skills": "Clean Code,Software Engineering,Best Practices,Refactoring", "level": "Intermediate", "rating": 4.6, "provider": "Coursera", "organization": "Coursera", "subject": "Software Engineering"},
    {"course_name": "System Design", "skills": "System Design,Architecture,Scalability,Distributed Systems", "level": "Advanced", "rating": 4.6, "provider": "Coursera", "organization": "Coursera", "subject": "Software Architecture"},
    {"course_name": "Domain-Driven Design", "skills": "DDD,Software Architecture,Design Patterns,Microservices", "level": "Advanced", "rating": 4.5, "provider": "Coursera", "organization": "Coursera", "subject": "Software Architecture"},
    {"course_name": "Event-Driven Architecture", "skills": "Event-Driven,Architecture,Kafka,Microservices", "level": "Advanced", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Software Architecture"},
    {"course_name": "API Design Best Practices", "skills": "API Design,REST,OpenAPI,Backend", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Coursera", "subject": "Software Architecture"},
    {"course_name": "OAuth and API Security", "skills": "OAuth,JWT,API Security,Authentication", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Coursera", "subject": "Security"},
    {"course_name": "SOC Analyst Training", "skills": "SOC,SIEM,Threat Detection,Security Operations", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Security"},
    {"course_name": "Incident Response", "skills": "Incident Response,Security,Forensics,Cybersecurity", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Security"},
    {"course_name": "DevSecOps", "skills": "DevSecOps,Security,CI/CD,Automation", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Coursera", "subject": "Security"},
    {"course_name": "Product Management Fundamentals", "skills": "Product Management,Agile,User Stories,Roadmaps", "level": "Beginner", "rating": 4.5, "provider": "Coursera", "organization": "Coursera", "subject": "Product"},
    {"course_name": "Data Product Management", "skills": "Data Product,Product Management,Analytics,ML Products", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Product"},
    {"course_name": "Technical Writing", "skills": "Technical Writing,Documentation,Communication", "level": "Beginner", "rating": 4.6, "provider": "Coursera", "organization": "Google", "subject": "Communication"},
    {"course_name": "Technical Presentation Skills", "skills": "Presentation,Communication,Public Speaking", "level": "Beginner", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Communication"},
    {"course_name": "Engineering Leadership", "skills": "Leadership,Management,Engineering,Team Building", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Coursera", "subject": "Leadership"},
    {"course_name": "Technical Interview Preparation", "skills": "Interviews,Algorithms,System Design,Problem Solving", "level": "Intermediate", "rating": 4.6, "provider": "Coursera", "organization": "Coursera", "subject": "Career"},
    {"course_name": "Time Series Analysis", "skills": "Time Series,Forecasting,Statistics,Python", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Coursera", "subject": "Data Science"},
    {"course_name": "A/B Testing", "skills": "A/B Testing,Statistics,Experimentation,Data Analysis", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Google", "subject": "Data Science"},
    {"course_name": "Causal Inference", "skills": "Causal Inference,Statistics,Data Science,Research", "level": "Advanced", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Data Science"},
    {"course_name": "Bayesian Statistics", "skills": "Bayesian Statistics,Statistics,Probability,Data Science", "level": "Advanced", "rating": 4.5, "provider": "Coursera", "organization": "Duke University", "subject": "Data Science"},
    {"course_name": "XGBoost for Machine Learning", "skills": "XGBoost,Machine Learning,Gradient Boosting,Python", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Coursera", "subject": "Machine Learning"},
    {"course_name": "Neural Network Optimization", "skills": "Neural Networks,Optimization,Deep Learning,Machine Learning", "level": "Advanced", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Machine Learning"},
    {"course_name": "Graph Neural Networks", "skills": "GNN,Graph Neural Networks,Deep Learning,Machine Learning", "level": "Advanced", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Machine Learning"},
    {"course_name": "AutoML and Hyperparameter Tuning", "skills": "AutoML,Hyperparameter Tuning,Machine Learning,Optimization", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Machine Learning"},
    {"course_name": "Explainable AI", "skills": "Explainable AI,XAI,Machine Learning,Interpretability", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Machine Learning"},
    {"course_name": "Federated Learning", "skills": "Federated Learning,Privacy,Machine Learning,Distributed Systems", "level": "Advanced", "rating": 4.3, "provider": "Coursera", "organization": "Coursera", "subject": "Machine Learning"},
    {"course_name": "Speech Recognition", "skills": "Speech Recognition,ASR,Deep Learning,Audio Processing", "level": "Advanced", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Machine Learning"},
    {"course_name": "Recommendation Systems", "skills": "Recommendation Systems,Collaborative Filtering,Machine Learning,Python", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Coursera", "subject": "Machine Learning"},
    {"course_name": "Anomaly Detection", "skills": "Anomaly Detection,Machine Learning,Statistics,Python", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Machine Learning"},
    {"course_name": "Text Classification with Deep Learning", "skills": "Text Classification,NLP,Deep Learning,Python", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Coursera", "subject": "Natural Language Processing"},
    {"course_name": "Named Entity Recognition", "skills": "NER,NLP,Deep Learning,spaCy", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Natural Language Processing"},
    {"course_name": "Sentiment Analysis", "skills": "Sentiment Analysis,NLP,Machine Learning,Python", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Coursera", "subject": "Natural Language Processing"},
    {"course_name": "Question Answering Systems", "skills": "Question Answering,NLP,Transformers,Deep Learning", "level": "Advanced", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Natural Language Processing"},
    {"course_name": "Machine Translation", "skills": "Machine Translation,NLP,Seq2Seq,Transformers", "level": "Advanced", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Natural Language Processing"},
    {"course_name": "Text Summarization", "skills": "Text Summarization,NLP,Transformers,Deep Learning", "level": "Advanced", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Natural Language Processing"},
    {"course_name": "Chatbot Development", "skills": "Chatbots,NLP,Dialog Systems,Python", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Coursera", "subject": "Natural Language Processing"},
    {"course_name": "Face Recognition", "skills": "Face Recognition,Computer Vision,Deep Learning,OpenCV", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Computer Vision"},
    {"course_name": "Pose Estimation", "skills": "Pose Estimation,Computer Vision,Deep Learning,OpenCV", "level": "Advanced", "rating": 4.3, "provider": "Coursera", "organization": "Coursera", "subject": "Computer Vision"},
    {"course_name": "Video Analysis", "skills": "Video Analysis,Computer Vision,Deep Learning,Python", "level": "Advanced", "rating": 4.3, "provider": "Coursera", "organization": "Coursera", "subject": "Computer Vision"},
    {"course_name": "OCR and Document Processing", "skills": "OCR,Document Processing,Computer Vision,Python", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Computer Vision"},
    {"course_name": "3D Computer Vision", "skills": "3D Vision,Computer Vision,Point Clouds,Deep Learning", "level": "Advanced", "rating": 4.3, "provider": "Coursera", "organization": "Coursera", "subject": "Computer Vision"},
    {"course_name": "Medical Image Analysis", "skills": "Medical Imaging,Computer Vision,Deep Learning,Healthcare", "level": "Advanced", "rating": 4.5, "provider": "Coursera", "organization": "Coursera", "subject": "Computer Vision"},
    {"course_name": "Satellite Image Analysis", "skills": "Satellite Imagery,Remote Sensing,Computer Vision,GIS", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Computer Vision"},
    {"course_name": "AWS Machine Learning", "skills": "AWS,SageMaker,Machine Learning,Cloud", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Amazon Web Services", "subject": "Cloud"},
    {"course_name": "Google Cloud Machine Learning", "skills": "GCP,Vertex AI,Machine Learning,Cloud", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Google Cloud", "subject": "Cloud"},
    {"course_name": "Azure Machine Learning", "skills": "Azure,Azure ML,Machine Learning,Cloud", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "Microsoft", "subject": "Cloud"},
    {"course_name": "AWS Data Engineering", "skills": "AWS,Glue,Redshift,Data Engineering", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Amazon Web Services", "subject": "Cloud"},
    {"course_name": "Google Cloud Data Engineering", "skills": "GCP,BigQuery,Dataflow,Data Engineering", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Google Cloud", "subject": "Cloud"},
    {"course_name": "Azure Data Engineering", "skills": "Azure,Synapse,Data Factory,Data Engineering", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "Microsoft", "subject": "Cloud"},
    {"course_name": "Serverless Computing", "skills": "Serverless,Lambda,Cloud Functions,FaaS", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Cloud"},
    {"course_name": "Cloud Cost Optimization", "skills": "FinOps,Cloud Cost,Optimization,Cloud", "level": "Intermediate", "rating": 4.3, "provider": "Coursera", "organization": "Coursera", "subject": "Cloud"},
    {"course_name": "Site Reliability Engineering", "skills": "SRE,Reliability,DevOps,Monitoring", "level": "Advanced", "rating": 4.5, "provider": "Coursera", "organization": "Google", "subject": "DevOps"},
    {"course_name": "Chaos Engineering", "skills": "Chaos Engineering,Resilience,Testing,DevOps", "level": "Advanced", "rating": 4.3, "provider": "Coursera", "organization": "Coursera", "subject": "DevOps"},
    {"course_name": "GitOps with ArgoCD", "skills": "GitOps,ArgoCD,Kubernetes,DevOps", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "DevOps"},
    {"course_name": "Service Mesh with Istio", "skills": "Istio,Service Mesh,Kubernetes,Microservices", "level": "Advanced", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "DevOps"},
    {"course_name": "Helm for Kubernetes", "skills": "Helm,Kubernetes,DevOps,Package Management", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "DevOps"},
    {"course_name": "GitHub Actions", "skills": "GitHub Actions,CI/CD,DevOps,Automation", "level": "Beginner", "rating": 4.5, "provider": "Coursera", "organization": "GitHub", "subject": "DevOps"},
    {"course_name": "GitLab CI/CD", "skills": "GitLab CI,CI/CD,DevOps,Automation", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "GitLab", "subject": "DevOps"},
    {"course_name": "Neo4j Graph Database", "skills": "Neo4j,Graph Database,Cypher,NoSQL", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "Neo4j", "subject": "Database"},
    {"course_name": "Apache Cassandra", "skills": "Cassandra,NoSQL,Distributed Database,Big Data", "level": "Intermediate", "rating": 4.3, "provider": "Coursera", "organization": "DataStax", "subject": "Database"},
    {"course_name": "InfluxDB Time Series Database", "skills": "InfluxDB,Time Series,Database,Monitoring", "level": "Intermediate", "rating": 4.3, "provider": "Coursera", "organization": "InfluxData", "subject": "Database"},
    {"course_name": "DynamoDB", "skills": "DynamoDB,NoSQL,AWS,Database", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "Amazon Web Services", "subject": "Database"},
    {"course_name": "Apache Flink", "skills": "Flink,Stream Processing,Big Data,Real-time", "level": "Advanced", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Big Data"},
    {"course_name": "Delta Lake", "skills": "Delta Lake,Data Lake,Spark,Data Engineering", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "Databricks", "subject": "Big Data"},
    {"course_name": "Apache Iceberg", "skills": "Iceberg,Data Lake,Big Data,Data Engineering", "level": "Intermediate", "rating": 4.3, "provider": "Coursera", "organization": "Coursera", "subject": "Big Data"},
    {"course_name": "Databricks Platform", "skills": "Databricks,Spark,Data Engineering,Machine Learning", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Databricks", "subject": "Big Data"},
    {"course_name": "Palantir Foundry", "skills": "Palantir,Data Integration,Analytics,Enterprise", "level": "Intermediate", "rating": 4.3, "provider": "Coursera", "organization": "Palantir", "subject": "Big Data"},
    {"course_name": "Fivetran Data Integration", "skills": "Fivetran,ETL,Data Integration,Cloud", "level": "Beginner", "rating": 4.4, "provider": "Coursera", "organization": "Fivetran", "subject": "Data Engineering"},
    {"course_name": "Airbyte Data Integration", "skills": "Airbyte,ETL,Data Integration,Open Source", "level": "Beginner", "rating": 4.3, "provider": "Coursera", "organization": "Airbyte", "subject": "Data Engineering"},
    {"course_name": "Great Expectations Data Quality", "skills": "Great Expectations,Data Quality,Testing,Python", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Data Engineering"},
    {"course_name": "Monte Carlo Data Observability", "skills": "Data Observability,Data Quality,Monitoring,Analytics", "level": "Intermediate", "rating": 4.3, "provider": "Coursera", "organization": "Monte Carlo", "subject": "Data Engineering"},
    {"course_name": "Metabase Analytics", "skills": "Metabase,Business Intelligence,SQL,Analytics", "level": "Beginner", "rating": 4.4, "provider": "Coursera", "organization": "Metabase", "subject": "Business Intelligence"},
    {"course_name": "Superset Analytics", "skills": "Superset,Business Intelligence,SQL,Visualization", "level": "Beginner", "rating": 4.3, "provider": "Coursera", "organization": "Apache", "subject": "Business Intelligence"},
    {"course_name": "Streamlit for Data Apps", "skills": "Streamlit,Python,Data Apps,Visualization", "level": "Beginner", "rating": 4.5, "provider": "Coursera", "organization": "Streamlit", "subject": "Data Science"},
    {"course_name": "Gradio for ML Demos", "skills": "Gradio,Python,ML Demos,Web Apps", "level": "Beginner", "rating": 4.4, "provider": "Coursera", "organization": "Hugging Face", "subject": "Machine Learning"},
    {"course_name": "Weights & Biases MLOps", "skills": "Weights & Biases,MLOps,Experiment Tracking,Machine Learning", "level": "Intermediate", "rating": 4.5, "provider": "Coursera", "organization": "Weights & Biases", "subject": "Machine Learning"},
    {"course_name": "DVC for ML Version Control", "skills": "DVC,Version Control,MLOps,Data Science", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "Iterative", "subject": "Machine Learning"},
    {"course_name": "Label Studio for Data Labeling", "skills": "Label Studio,Data Labeling,Machine Learning,Annotation", "level": "Beginner", "rating": 4.3, "provider": "Coursera", "organization": "Heartex", "subject": "Machine Learning"},
    {"course_name": "Kubeflow for ML Pipelines", "skills": "Kubeflow,MLOps,Kubernetes,Machine Learning", "level": "Advanced", "rating": 4.4, "provider": "Coursera", "organization": "Google", "subject": "Machine Learning"},
    {"course_name": "Ray for Distributed Computing", "skills": "Ray,Distributed Computing,Python,Machine Learning", "level": "Advanced", "rating": 4.4, "provider": "Coursera", "organization": "Anyscale", "subject": "Machine Learning"},
    {"course_name": "Dask for Parallel Computing", "skills": "Dask,Parallel Computing,Python,Big Data", "level": "Intermediate", "rating": 4.3, "provider": "Coursera", "organization": "Coiled", "subject": "Big Data"},
    {"course_name": "Polars for Data Analysis", "skills": "Polars,Data Analysis,Python,DataFrames", "level": "Intermediate", "rating": 4.4, "provider": "Coursera", "organization": "Coursera", "subject": "Data Science"},
    {"course_name": "DuckDB for Analytics", "skills": "DuckDB,SQL,Analytics,Database", "level": "Beginner", "rating": 4.4, "provider": "Coursera", "organization": "DuckDB", "subject": "Database"}
]

def main():
    # Load existing courses
    data_dir = Path(__file__).parent.parent / "data" / "courses_raw"
    json_path = data_dir / "combined_dataset.json"
    
    with open(json_path, 'r', encoding='utf-8') as f:
        courses = json.load(f)
    
    print(f"Existing courses: {len(courses)}")
    
    # Add new courses
    base_url = "https://www.coursera.org/learn/"
    for i, course in enumerate(additional_courses):
        url_slug = course["course_name"].lower().replace(" ", "-").replace("/", "-")
        new_course = {
            "url": f"{base_url}{url_slug}",
            "type": "Course",
            "course_name": course["course_name"],
            "organization": course["organization"],
            "instructor": course["organization"],
            "rating": course["rating"],
            "nu_reviews": 100000 + (i * 10000),
            "description": f"Learn {course['course_name']}. Comprehensive course covering {course['skills'].replace(',', ', ')}.",
            "skills": course["skills"],
            "level": course["level"],
            "Duration": "4 weeks",
            "subject": course["subject"],
            "provider": course["provider"]
        }
        courses.append(new_course)
    
    print(f"Total courses after adding: {len(courses)}")
    
    # Save updated courses
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(courses, f, indent=2, ensure_ascii=False)
    
    print(f"Saved {len(courses)} courses to {json_path}")
    
    # Delete the normalized CSV so it gets regenerated
    normalized_csv = data_dir.parent / "courses_normalized.csv"
    if normalized_csv.exists():
        normalized_csv.unlink()
        print(f"Deleted {normalized_csv} for regeneration")

if __name__ == "__main__":
    main()
