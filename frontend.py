import streamlit as st
import requests
import json
from io import BytesIO

# --- Configuration ---
# The URL for the FastAPI backend. This will be the local URL for testing,
# and the deployed URL for the final version.
# For local testing, ensure the backend is running on http://127.0.0.1:8000
BACKEND_URL = "http://127.0.0.1:8000"

# --- Streamlit UI ---
st.set_page_config(
    page_title="GenAI Resume Analyzer",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("🤖 GenAI Resume Analyzer")
st.markdown("Analyze your resume against a job description using AI-powered semantic matching and detailed feedback.")

# --- Sidebar for Instructions ---
with st.sidebar:
    st.header("Instructions")
    st.markdown("""
    1. **Upload your Resume:** Select your resume in **PDF format**.
    2. **Paste Job Description:** Copy and paste the full text of the job description.
    3. **Analyze:** Click the button to get your match score and personalized feedback.
    
    ---
    
    **Backend Status:**
    """)
    
    # Health Check
    try:
        health_response = requests.get(f"{BACKEND_URL}/health", timeout=5)
        if health_response.status_code == 200 and health_response.json().get("status") == "ok":
            st.success("✅ Backend API is **Online**")
        else:
            st.warning(f"⚠️ Backend API is **Offline** or unhealthy: {health_response.status_code}")
    except requests.exceptions.ConnectionError:
        st.error("❌ Backend API is **Unreachable**")
    except Exception as e:
        st.error(f"❌ Health Check Error: {e}")

# --- Main Content ---
uploaded_file = st.file_uploader("Upload your Resume (PDF)", type=["pdf"])
job_description = st.text_area("Paste the Job Description here", height=300)

analyze_button = st.button("Analyze Resume", type="primary")

if analyze_button:
    if not uploaded_file:
        st.error("Please upload a PDF resume.")
    elif not job_description.strip():
        st.error("Please paste the job description.")
    else:
        # Prepare the file and data for the POST request
        files = {
            "resume_pdf": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")
        }
        data = {
            "job_description": job_description
        }
        
        with st.spinner("Analyzing your resume... This may take a moment as the AI processes the data."):
            try:
                # Send the request to the FastAPI backend
                response = requests.post(
                    f"{BACKEND_URL}/analyze", 
                    files=files, 
                    data=data,
                    timeout=120 # Increased timeout for LLM call
                )
                
                if response.status_code == 200:
                    result = response.json()
                    
                    st.success("Analysis Complete!")
                    
                    # --- Display Results ---
                    
                    # 1. Match Score
                    match_score = result.get("match_score", 0)
                    st.subheader("Overall Match Score")
                    
                    # Color the score based on the value
                    if match_score >= 80:
                        score_color = "green"
                    elif match_score >= 50:
                        score_color = "orange"
                    else:
                        score_color = "red"
                        
                    st.markdown(f"""
                    <div style="text-align: center; padding: 20px; border: 2px solid {score_color}; border-radius: 10px;">
                        <h1 style="color: {score_color}; font-size: 60px; margin: 0;">{match_score}%</h1>
                        <p style="font-size: 20px; margin: 0;">Semantic Match</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    st.divider()
                    
                    # 2. Detailed Feedback
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.subheader("Missing Skills & Keywords")
                        missing_skills = result.get("missing_skills", [])
                        if missing_skills:
                            st.markdown("The following key skills from the job description were not clearly identified in your resume:")
                            for skill in missing_skills:
                                st.error(f"• {skill}")
                        else:
                            st.info("No significant missing skills identified! Great job.")
                            
                    with col2:
                        st.subheader("Improvement Suggestions")
                        suggestions = result.get("improvement_suggestions", [])
                        if suggestions:
                            st.markdown("Actionable steps to strengthen your resume for this role:")
                            for i, suggestion in enumerate(suggestions, 1):
                                st.warning(f"{i}. {suggestion}")
                        else:
                            st.info("The AI found your resume to be highly optimized for this role.")
                            
                    st.divider()
                    
                    # 3. Human Explanation
                    st.subheader("Human-Readable Explanation")
                    st.info(result.get("human_explanation", "No explanation provided."))
                    
                    # Optional: Download Results Button
                    result_json_str = json.dumps(result, indent=4)
                    st.download_button(
                        label="Download Analysis JSON",
                        data=result_json_str,
                        file_name="resume_analysis_report.json",
                        mime="application/json"
                    )
                    
                elif response.status_code == 400:
                    st.error(f"Input Error: {response.json().get('detail', 'Invalid file type or missing data.')}")
                elif response.status_code == 422:
                    st.error(f"Processing Error: {response.json().get('detail', 'Could not extract text from PDF or other data validation issue.')}")
                elif response.status_code == 500:
                    st.error(f"Server Error: {response.json().get('detail', 'An unexpected error occurred on the backend.')}")
                else:
                    st.error(f"An unknown error occurred (Status Code: {response.status_code}).")
                    st.json(response.json())
                    
            except requests.exceptions.ConnectionError:
                st.error(f"Connection Error: Could not connect to the backend at {BACKEND_URL}. Please ensure the FastAPI server is running.")
            except Exception as e:
                st.error(f"An unexpected error occurred: {e}")
                
# --- Footer ---
st.markdown("---")
st.caption("Built with FastAPI, Streamlit, and GenAI.")
