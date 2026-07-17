import streamlit as st
import ollama
from pypdf import PdfReader

# 1. Page Layout
st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")
st.title("📄 Local AI Resume Analyzer & ATS Scorer")
st.caption("Scan resumes privately using local AI.")

# 2. Layout Columns
col1, col2 = st.columns(2)

with col1:
    st.subheader("1. Paste Job Description")
    job_description = st.text_area("Paste the target job details here...", height=250)

with col2:
    st.subheader("2. Upload Resume")
    # Updated to accept BOTH PDF and TXT files smoothly
    uploaded_file = st.file_uploader("Upload resume (PDF or TXT format)", type=["pdf", "txt"])

# 3. Processing and Analysis Logic
if st.button("Analyze Resume", type="primary"):
    if not job_description:
        st.warning("Please paste a job description first.")
    elif not uploaded_file:
        st.warning("Please upload a file first.")
    else:
        with st.spinner("Extracting text and analyzing matching parameters..."):
            try:
                resume_text = ""
                
                # Check if the uploaded file is a true PDF or just text
                if uploaded_file.name.endswith(".txt"):
                    resume_text = uploaded_file.read().decode("utf-8")
                else:
                    # Try reading as PDF, fallback to text if it's a disguised text file
                    try:
                        pdf_reader = PdfReader(uploaded_file)
                        for page in pdf_reader.pages:
                            resume_text += page.extract_text() or ""
                    except Exception:
                        # If pypdf crashes, read it safely as raw text
                        uploaded_file.seek(0)
                        resume_text = uploaded_file.read().decode("utf-8")
                
                if not resume_text.strip():
                    st.error("Could not extract any text from the uploaded file. Please check the file content.")
                    st.stop()

                # Construct a highly structured prompt for the LLM
                analysis_prompt = f"""
                You are an expert HR Manager and Technical Recruiter. Analyze the following Resume text against the target Job Description.
                
                ### Target Job Description:
                {job_description}
                
                ### Applicant Resume:
                {resume_text}
                
                Provide a highly structured feedback document formatted cleanly in Markdown containing:
                1. **ATS Match Score**: Provide an estimated matching percentage (0% to 100%) based on skills and experience alignment.
                2. **Missing Keywords / Hard Skills**: Identify vital skills mentioned in the job post that are absent or weak in the resume.
                3. **Strengths**: Bullet points of what aligns perfectly.
                4. **Actionable Suggestions**: Specific adjustments to make to the resume text to improve application success.
                """
                
                # Using the lightweight model we pulled earlier
                response = ollama.chat(
                    model='llama3.2:1b', 
                    messages=[{"role": "user", "content": analysis_prompt}]
                )
                
                # 4. Display Results
                st.success("Analysis Complete!")
                st.markdown("---")
                st.subheader("📋 Optimization Report")
                st.markdown(response['message']['content'])
                
            except Exception as e:
                st.error(f"An unexpected error occurred: {e}")