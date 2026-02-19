"""Generate 1000 job titles with descriptions."""
import csv
from pathlib import Path
import random

# Base job templates
base_jobs = {
    "Software Engineer": "Develop software applications. Requires expertise in Python, Java, JavaScript, and software design patterns. Must understand Git, testing, and agile methodologies.",
    "Data Scientist": "Analyze data and build ML models. Requires expertise in Python, SQL, statistics, and machine learning. Must understand data visualization and experimentation.",
    "Data Engineer": "Build data pipelines. Requires expertise in SQL, Python, Spark, and cloud platforms. Must understand ETL, data warehousing, and distributed systems.",
    "Machine Learning Engineer": "Build ML systems. Requires expertise in Python, TensorFlow, PyTorch, and MLOps. Must understand model training and deployment.",
    "DevOps Engineer": "Manage infrastructure and CI/CD. Requires expertise in Docker, Kubernetes, and cloud platforms. Must understand automation and monitoring.",
    "Security Engineer": "Build secure systems. Requires expertise in security tools and practices. Must understand threats and vulnerabilities.",
    "Frontend Developer": "Build user interfaces. Requires expertise in JavaScript, React, and CSS. Must understand responsive design and accessibility.",
    "Backend Developer": "Build server applications. Requires expertise in Python, Java, or Node.js. Must understand databases and APIs.",
    "Full Stack Developer": "Build complete applications. Requires expertise in frontend and backend technologies. Must understand databases and deployment.",
    "Mobile Developer": "Build mobile apps. Requires expertise in Swift, Kotlin, or React Native. Must understand mobile UX.",
    "Cloud Architect": "Design cloud solutions. Requires expertise in AWS, GCP, or Azure. Must understand scalability and security.",
    "Product Manager": "Manage product development. Requires understanding of user needs and business goals. Must understand agile and roadmaps.",
    "QA Engineer": "Test software quality. Requires expertise in testing methodologies and automation. Must understand CI/CD integration.",
    "Database Administrator": "Manage databases. Requires expertise in SQL and database administration. Must understand performance and security.",
    "Network Engineer": "Design networks. Requires expertise in networking protocols and security. Must understand architecture.",
    "Systems Administrator": "Manage IT systems. Requires expertise in Linux, Windows, and networking. Must understand troubleshooting.",
    "Technical Writer": "Create documentation. Requires strong writing skills. Must understand technical systems.",
    "UX Designer": "Design user experiences. Requires expertise in UX methods and tools. Must understand user research.",
    "Data Analyst": "Analyze business data. Requires expertise in SQL, Excel, and visualization tools. Must understand statistics.",
    "Business Analyst": "Analyze business processes. Requires understanding of business operations. Must understand requirements.",
    "Project Manager": "Manage projects. Requires project management skills. Must understand delivery and stakeholders.",
    "Scrum Master": "Facilitate agile processes. Requires expertise in Scrum. Must understand team dynamics.",
    "Site Reliability Engineer": "Ensure system reliability. Requires expertise in monitoring and automation. Must understand SLOs.",
    "Platform Engineer": "Build developer platforms. Requires expertise in infrastructure. Must understand developer experience.",
    "AI Research Scientist": "Conduct AI research. Requires expertise in deep learning and research methods. Must understand experimentation.",
    "NLP Engineer": "Build NLP systems. Requires expertise in transformers and NLP libraries. Must understand language models.",
    "Computer Vision Engineer": "Build CV systems. Requires expertise in image processing and deep learning. Must understand CNNs.",
    "Robotics Engineer": "Build robotic systems. Requires expertise in ROS and control systems. Must understand sensors.",
    "Blockchain Developer": "Build blockchain apps. Requires expertise in Solidity and smart contracts. Must understand cryptography.",
    "Game Developer": "Create video games. Requires expertise in Unity or Unreal Engine, C# and C++. Must understand 3D graphics, game physics, and gameplay programming.",
}

# Levels
levels = ["Junior", "Mid-Level", "Senior", "Lead", "Staff", "Principal", "Associate", "Entry-Level"]

# Domains/Industries
domains = ["Healthcare", "Finance", "E-commerce", "Gaming", "Fintech", "EdTech", "AdTech", "MarTech", 
           "Automotive", "Aerospace", "Retail", "Insurance", "Banking", "Telecom", "Media", "Entertainment",
           "Travel", "Logistics", "Manufacturing", "Energy", "Government", "Defense", "Biotech", "Pharma"]

# Technologies for specialization
technologies = {
    "Python": "Python programming and ecosystem",
    "Java": "Java and Spring framework",
    "JavaScript": "JavaScript and Node.js ecosystem",
    "React": "React and frontend development",
    "Angular": "Angular framework",
    "Vue.js": "Vue.js framework",
    "AWS": "Amazon Web Services cloud platform",
    "Azure": "Microsoft Azure cloud platform",
    "GCP": "Google Cloud Platform",
    "Kubernetes": "Kubernetes container orchestration",
    "Docker": "Docker containerization",
    "Terraform": "Terraform infrastructure as code",
    "PostgreSQL": "PostgreSQL database",
    "MongoDB": "MongoDB NoSQL database",
    "Redis": "Redis caching and data store",
    "Kafka": "Apache Kafka streaming",
    "Spark": "Apache Spark big data processing",
    "TensorFlow": "TensorFlow machine learning",
    "PyTorch": "PyTorch deep learning",
    "Elasticsearch": "Elasticsearch search and analytics",
    "GraphQL": "GraphQL API development",
    "Golang": "Go programming language",
    "Rust": "Rust systems programming",
    "Scala": "Scala and functional programming",
    "iOS": "iOS mobile development with Swift",
    "Android": "Android mobile development with Kotlin",
    "Unity": "Unity game engine and C#",
    "Unreal": "Unreal Engine and C++",
    "Salesforce": "Salesforce platform development",
    "SAP": "SAP enterprise systems",
}

# Additional specialized roles
specialized_roles = [
    ("API Developer", "Design and build APIs. Requires expertise in REST, GraphQL, and API design. Must understand authentication."),
    ("Microservices Developer", "Build microservices. Requires expertise in containerization and distributed systems."),
    ("ETL Developer", "Build ETL pipelines. Requires expertise in SQL and data transformation."),
    ("BI Developer", "Build BI solutions. Requires expertise in BI tools and data modeling."),
    ("Automation Engineer", "Build automation solutions. Requires expertise in scripting and automation tools."),
    ("Release Engineer", "Manage releases. Requires expertise in CI/CD and deployment."),
    ("Build Engineer", "Manage build systems. Requires expertise in build tools."),
    ("Performance Engineer", "Optimize performance. Requires expertise in profiling and optimization."),
    ("Chaos Engineer", "Test system resilience. Requires expertise in chaos engineering."),
    ("MLOps Engineer", "Manage ML operations. Requires expertise in ML platforms and deployment."),
    ("DataOps Engineer", "Manage data operations. Requires expertise in data pipelines."),
    ("FinOps Engineer", "Optimize cloud costs. Requires expertise in cloud cost management."),
    ("Observability Engineer", "Build observability solutions. Requires expertise in monitoring and tracing."),
    ("Incident Manager", "Manage incidents. Requires expertise in incident response."),
    ("Solutions Architect", "Design solutions. Requires broad technical knowledge."),
    ("Enterprise Architect", "Design enterprise systems. Requires understanding of business and technology."),
    ("Technical Architect", "Design technical solutions. Requires deep technical expertise."),
    ("Security Architect", "Design security solutions. Requires deep security expertise."),
    ("Data Architect", "Design data systems. Requires expertise in data modeling."),
    ("Integration Architect", "Design integrations. Requires expertise in APIs and middleware."),
    ("Penetration Tester", "Test security. Requires expertise in ethical hacking."),
    ("SOC Analyst", "Monitor security. Requires expertise in SIEM and threat detection."),
    ("Threat Hunter", "Hunt threats. Requires expertise in threat analysis."),
    ("Malware Analyst", "Analyze malware. Requires expertise in reverse engineering."),
    ("Forensics Analyst", "Conduct forensics. Requires expertise in digital forensics."),
    ("Compliance Analyst", "Ensure compliance. Requires expertise in regulations."),
    ("Privacy Engineer", "Implement privacy. Requires expertise in privacy regulations."),
    ("IAM Engineer", "Manage identity. Requires expertise in IAM systems."),
    ("Cryptography Engineer", "Build crypto systems. Requires expertise in cryptography."),
    ("VR Developer", "Build VR experiences. Requires expertise in VR platforms."),
    ("AR Developer", "Build AR experiences. Requires expertise in ARKit/ARCore."),
    ("IoT Engineer", "Build IoT systems. Requires expertise in embedded systems."),
    ("Embedded Engineer", "Build embedded software. Requires expertise in C and microcontrollers."),
    ("Firmware Engineer", "Build firmware. Requires expertise in low-level programming."),
    ("FPGA Engineer", "Build FPGA systems. Requires expertise in VHDL/Verilog."),
    ("Hardware Engineer", "Design hardware. Requires expertise in digital design."),
    ("Test Automation Engineer", "Build test automation. Requires expertise in testing frameworks."),
    ("Performance Test Engineer", "Test performance. Requires expertise in load testing."),
    ("Security Test Engineer", "Test security. Requires expertise in security testing."),
    ("Mobile Test Engineer", "Test mobile apps. Requires expertise in mobile testing."),
    ("Technical Support Engineer", "Provide support. Requires troubleshooting skills."),
    ("Customer Success Engineer", "Ensure success. Requires technical and customer skills."),
    ("Sales Engineer", "Support sales. Requires technical and sales skills."),
    ("Solutions Engineer", "Design solutions. Requires consulting skills."),
    ("Implementation Engineer", "Implement solutions. Requires deployment skills."),
    ("Training Specialist", "Provide training. Requires training skills."),
    ("Developer Advocate", "Advocate for developers. Requires technical and communication skills."),
    ("Technical Evangelist", "Promote technology. Requires technical and marketing skills."),
    ("Engineering Manager", "Manage engineers. Requires technical and leadership skills."),
    ("Technical Lead", "Lead technical projects. Requires strong technical skills."),
    ("CTO", "Lead technology strategy. Requires deep technical and business expertise."),
    ("VP of Engineering", "Lead engineering org. Requires extensive leadership experience."),
    ("Director of Engineering", "Direct engineering. Requires broad technical expertise."),
]

def generate_jobs():
    jobs = []
    seen = set()
    
    # Add base jobs with levels
    for job, desc in base_jobs.items():
        for level in levels:
            title = f"{level} {job}"
            if title not in seen:
                jobs.append((title, desc.replace("Requires", f"{level} role. Requires")))
                seen.add(title)
    
    # Add domain-specific jobs
    for job in list(base_jobs.keys())[:15]:
        for domain in domains:
            title = f"{domain} {job}"
            if title not in seen:
                desc = f"Work as {job} in {domain} industry. Requires domain expertise and technical skills specific to {domain.lower()}."
                jobs.append((title, desc))
                seen.add(title)
    
    # Add technology-specific jobs
    for tech, tech_desc in technologies.items():
        title = f"{tech} Developer"
        if title not in seen:
            jobs.append((title, f"Develop with {tech}. Requires expertise in {tech_desc}. Must understand best practices."))
            seen.add(title)
        
        title = f"{tech} Engineer"
        if title not in seen:
            jobs.append((title, f"Engineer {tech} solutions. Requires deep expertise in {tech_desc}."))
            seen.add(title)
        
        title = f"Senior {tech} Developer"
        if title not in seen:
            jobs.append((title, f"Lead {tech} development. Requires 5+ years expertise in {tech_desc}."))
            seen.add(title)
    
    # Add specialized roles
    for title, desc in specialized_roles:
        if title not in seen:
            jobs.append((title, desc))
            seen.add(title)
        # Add senior versions
        senior_title = f"Senior {title}"
        if senior_title not in seen:
            jobs.append((senior_title, f"Lead {title.lower()} efforts. " + desc))
            seen.add(senior_title)
    
    # Add manager roles
    for job in list(base_jobs.keys())[:20]:
        title = f"{job} Manager"
        if title not in seen:
            jobs.append((title, f"Manage {job.lower()} teams. Requires expertise in {job.lower()} and people management."))
            seen.add(title)
    
    # Add more variations to reach 1000
    additional = [
        "Consultant", "Specialist", "Analyst", "Administrator", "Coordinator",
        "Architect", "Strategist", "Director", "Head", "Chief"
    ]
    
    base_areas = ["Data", "Cloud", "Security", "Platform", "Infrastructure", "Application",
                  "System", "Network", "Database", "Analytics", "AI", "ML", "DevOps", "QA"]
    
    for area in base_areas:
        for role in additional:
            title = f"{area} {role}"
            if title not in seen:
                jobs.append((title, f"Work as {area} {role}. Requires expertise in {area.lower()} and {role.lower()} skills."))
                seen.add(title)
    
    return jobs[:1000]  # Limit to 1000

# Generate and save
jobs = generate_jobs()
print(f"Generated {len(jobs)} jobs")

# Save to CSV
output_path = Path(__file__).parent.parent / "data" / "job_title_des.csv"
with open(output_path, 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['job_title', 'job_description'])
    for title, desc in jobs:
        writer.writerow([title, desc])

print(f"Saved to {output_path}")
