"""
SkillSage - Web UI
A beautiful Streamlit interface for personalized STEM learning path recommendations.
"""

import streamlit as st
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from nlp.role_processor import load_and_process_roles
from courses.course_repository import load_course_repository
from courses.course_preprocessor import preprocess_courses
from recommender.learning_path import generate_learning_path

# Page configuration
st.set_page_config(
    page_title="SkillSage - Learning Path Recommender",
    page_icon="graduation_cap",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1E3A8A;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #6B7280;
        text-align: center;
        margin-bottom: 2rem;
    }
    .skill-tag {
        display: inline-block;
        background-color: #DBEAFE;
        color: #1E40AF;
        padding: 0.25rem 0.75rem;
        border-radius: 9999px;
        margin: 0.25rem;
        font-size: 0.875rem;
    }
    .missing-skill-tag {
        display: inline-block;
        background-color: #FEE2E2;
        color: #991B1B;
        padding: 0.25rem 0.75rem;
        border-radius: 9999px;
        margin: 0.25rem;
        font-size: 0.875rem;
    }
    .course-card {
        background-color: #F9FAFB;
        border: 1px solid #E5E7EB;
        border-radius: 0.5rem;
        padding: 1rem;
        margin-bottom: 1rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 1rem;
        text-align: center;
    }
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.75rem 1.5rem;
        font-size: 1.1rem;
        font-weight: 600;
        border-radius: 0.5rem;
    }
    .stButton>button:hover {
        background: linear-gradient(135deg, #5a67d8 0%, #6b46c1 100%);
    }
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def load_components():
    """Load and cache the ML components."""
    data_dir = Path(__file__).parent / "data"
    
    # Preprocess courses if needed
    courses_csv = data_dir / "courses_normalized.csv"
    if not courses_csv.exists():
        courses_json = data_dir / "courses_raw" / "combined_dataset.json"
        preprocess_courses(str(courses_json), str(courses_csv))
    
    # Load components
    role_processor = load_and_process_roles(str(data_dir / "job_title_des.csv"))
    course_repo = load_course_repository(str(courses_csv))
    
    return role_processor, course_repo


def get_available_roles(role_processor):
    """Get list of available job roles."""
    return sorted(role_processor.get_all_roles())


def main():
    # Header
    st.markdown('<h1 class="main-header">SkillSage</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Your Personalized STEM Learning Path Recommender</p>', unsafe_allow_html=True)
    
    # Load components
    with st.spinner("Loading SkillSage..."):
        try:
            role_processor, course_repo = load_components()
            available_roles = get_available_roles(role_processor)
        except Exception as e:
            st.error(f"Error loading components: {e}")
            return
    
    # Sidebar
    with st.sidebar:
        st.image("https://img.icons8.com/fluency/96/graduation-cap.png", width=80)
        st.markdown("### About SkillSage")
        st.markdown("""
        SkillSage analyzes your current skills and target career goals to create 
        a personalized learning path with course recommendations.
        
        **Features:**
        - Skill gap analysis
        - Personalized learning paths
        - Course recommendations
        - Effort estimation
        """)
        
        st.markdown("---")
        st.markdown("### Quick Stats")
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Job Roles", len(available_roles))
        with col2:
            stats = course_repo.get_statistics()
            st.metric("Courses", stats['total_courses'])
    
    # Main content
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("### Your Profile")
        
        # Target Role Selection
        st.markdown("**Select Your Target Job Role**")
        target_role = st.selectbox(
            "Choose from available roles:",
            options=[""] + available_roles,
            index=0,
            help="Select the job role you want to transition to"
        )
        
        # Or enter custom role
        custom_role = st.text_input(
            "Or enter a custom role:",
            placeholder="e.g., AI Research Scientist",
            help="Type a role if not in the list above"
        )
        
        # Use custom role if provided
        final_target_role = custom_role if custom_role else target_role
        
        st.markdown("---")
        
        # Current Skills Input
        st.markdown("**Enter Your Current Skills**")
        skills_input = st.text_area(
            "List your skills (comma-separated):",
            placeholder="Python, SQL, Machine Learning, Data Analysis, Git",
            height=100,
            help="Enter your technical skills separated by commas"
        )
        
        # Parse skills
        current_skills = []
        if skills_input:
            current_skills = [s.strip() for s in skills_input.split(",") if s.strip()]
        
        # Display entered skills as tags
        if current_skills:
            st.markdown("**Your Skills:**")
            skills_html = " ".join([f'<span class="skill-tag">{skill}</span>' for skill in current_skills])
            st.markdown(skills_html, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Optional: Background description
        st.markdown("**Describe Your Background (Optional)**")
        background = st.text_area(
            "Tell us about your experience:",
            placeholder="I have 2 years of experience as a software developer...",
            height=100,
            help="This helps us better understand your profile"
        )
        
        st.markdown("---")
        
        # Generate button
        generate_clicked = st.button("Generate Learning Path", type="primary", use_container_width=True)
    
    with col2:
        st.markdown("### Your Learning Path")
        
        if generate_clicked:
            if not final_target_role:
                st.warning("Please select or enter a target job role.")
            else:
                with st.spinner("Analyzing your profile and generating recommendations..."):
                    try:
                        # Generate learning path
                        result = generate_learning_path(
                            target_role_text=final_target_role,
                            free_text_profile=background if background else None,
                            extra_skills=current_skills if current_skills else None,
                            role_processor=role_processor,
                            course_repository=course_repo
                        )
                        
                        if result.get("status") == "success":
                            # Store result in session state
                            st.session_state.result = result
                        else:
                            st.error(f"Error: {result.get('message', 'Unknown error')}")
                    except Exception as e:
                        st.error(f"Error generating learning path: {e}")
        
        # Display results if available
        if hasattr(st.session_state, 'result') and st.session_state.result:
            result = st.session_state.result
            
            # Matched Role
            st.success(f"**Matched Role:** {result['matched_role']} ({result['role_match_confidence']:.0%} confidence)")
            
            # Metrics row
            col_a, col_b, col_c = st.columns(3)
            with col_a:
                st.metric(
                    "Skill Coverage",
                    f"{result['coverage_percentage']:.0f}%",
                    help="Percentage of required skills you already have"
                )
            with col_b:
                st.metric(
                    "Skills to Learn",
                    len(result['missing_skills']),
                    help="Number of new skills to acquire"
                )
            with col_c:
                effort = result.get('learning_effort', {})
                st.metric(
                    "Est. Duration",
                    f"{effort.get('estimated_weeks', 0):.0f} weeks",
                    help="Estimated time at 10 hours/week"
                )
            
            st.markdown("---")
            
            # Missing Skills
            if result['missing_skills']:
                st.markdown("**Skills to Learn:**")
                missing_html = " ".join([f'<span class="missing-skill-tag">{skill}</span>' for skill in result['missing_skills']])
                st.markdown(missing_html, unsafe_allow_html=True)
            else:
                st.success("You already have all the required skills!")
            
            st.markdown("---")
            
            # Course Recommendations
            st.markdown("**Recommended Courses:**")
            
            courses = result.get('courses_path', [])
            if courses:
                # Group courses by skill
                courses_by_skill = {}
                for course in courses:
                    skill = course.get('skill', 'Other')
                    if skill not in courses_by_skill:
                        courses_by_skill[skill] = []
                    courses_by_skill[skill].append(course)
                
                # Display courses
                for skill, skill_courses in courses_by_skill.items():
                    with st.expander(f"Courses for: {skill.title()}", expanded=True):
                        for course in skill_courses[:2]:  # Show top 2 per skill
                            st.markdown(f"""
                            <div class="course-card">
                                <h4 style="margin:0; color:#1E3A8A;">{course['title']}</h4>
                                <p style="margin:0.5rem 0; color:#6B7280;">
                                    <strong>Provider:</strong> {course['provider'] or 'N/A'} | 
                                    <strong>Level:</strong> {course['level'] or 'N/A'} | 
                                    <strong>Rating:</strong> {course['rating'] or 'N/A'}/5
                                </p>
                                {f'<a href="{course["url"]}" target="_blank">View Course</a>' if course.get('url') else ''}
                            </div>
                            """, unsafe_allow_html=True)
            else:
                st.info("No specific courses found. Try adjusting your target role.")
            
            st.markdown("---")
            
            # Learning Path Summary
            with st.expander("View Full Analysis", expanded=False):
                st.markdown("**Your Current Skills:**")
                st.write(", ".join(result['user_skills']) if result['user_skills'] else "None specified")
                
                st.markdown("**Required Skills for Role:**")
                st.write(", ".join(result['required_skills']))
                
                st.markdown("**Skills You Already Have:**")
                st.write(", ".join(result['overlap_skills']) if result['overlap_skills'] else "None")
                
                difficulty = result.get('path_difficulty', {})
                st.markdown(f"**Difficulty Level:** {difficulty.get('difficulty_level', 'Unknown')}")
        
        else:
            # Placeholder when no results
            st.info("Enter your skills and target role, then click 'Generate Learning Path' to get personalized recommendations.")
            
            # Sample roles
            st.markdown("**Popular Target Roles:**")
            sample_roles = ["Machine Learning Engineer", "Data Scientist", "Full Stack Developer", 
                          "DevOps Engineer", "Cloud Architect", "NLP Engineer"]
            for role in sample_roles:
                st.markdown(f"- {role}")


if __name__ == "__main__":
    main()
