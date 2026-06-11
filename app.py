import streamlit as st
# Import your previous logic modules
from extract import extract_text_from_pdf
from matcher import calculate_match_score

# 1. Configure the Web Page Layout
st.set_page_config(page_title="Vanguard-01 AI Matcher", page_icon="🎯", layout="centered")

st.title("🎯 Vanguard-01: AI Resume & Skill Matcher")
st.write("Upload a technical document and paste a Job Description to verify matching alignment metrics instantly.")

st.markdown("---")

# 2. UI Inputs: File Uploader and Text Input Area
uploaded_file = st.file_uploader("Upload Target Resume (PDF Format Only)", type=["pdf"])
job_description = st.text_area("Paste the Target Job Description Here", height=200)

# 3. Action Button
if st.button("Run System Analysis"):
    if uploaded_file is not None and job_description.strip() != "":
        with st.spinner("Processing documents and executing matrix analysis..."):
            try:
                # Read the uploaded file text directly via the file object
                import pypdf
                reader = pypdf.PdfReader(uploaded_file)
                resume_text = ""
                for page in reader.pages:
                    text = page.extract_text()
                    if text:
                        resume_text += text + "\n"
                
                # Run the math engine
                score = calculate_match_score(resume_text, job_description)
                
                # Display Results
                st.success("Analysis Complete!")
                st.metric(label="System Compatibility Alignment Score", value=f"{score}%")
                
                # Visual Gauge Warning Indicator
                if score < 40:
                    st.warning("⚠️ Critical skill/keyword gaps detected. Optimization required.")
                elif score < 70:
                    st.info("💡 Moderate alignment. Adding missing keywords recommended.")
                else:
                    st.balloons()
                    st.success("🔥 High vector alignment! Document is optimized for this target role.")
                    
            except Exception as e:
                st.error(f"Execution Error: {str(e)}")
    else:
        st.error("Missing Input: Please ensure both the file is uploaded and Job Description is pasted.")