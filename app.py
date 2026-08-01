import streamlit as st

from parser.resume_parser import parse_resume
from utils.pipelines import analyze_resume


# Page configuration
st.set_page_config(
    page_title="AI CV Analyzer",
    page_icon="📄",
    layout="wide"
)


# Title
st.title("📄 AI Powered CV Analyzer")

st.write(
    "Upload your resume and compare it with a job description using AI."
)


# --------------------------------
# Upload Resume
# --------------------------------

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf", "docx"]
)


# --------------------------------
# Job Description
# --------------------------------

job_description = st.text_area(
    "Paste Job Description",
    height=250
)


# --------------------------------
# Analyze Button
# --------------------------------

if st.button("Analyze Resume"):


    if uploaded_file is None:

        st.warning(
            "Please upload a resume."
        )


    elif job_description.strip() == "":

        st.warning(
            "Please enter job description."
        )


    else:

        with st.spinner(
            "Analyzing Resume..."
        ):


            # Read PDF/DOCX
            resume_text = parse_resume(
                uploaded_file
            )


            # Run complete AI pipeline
            result = analyze_resume(

                resume_name=uploaded_file.name,

                resume_text=resume_text,

                job_description=job_description

            )


        st.success(
            "Analysis Completed!"
        )


        # --------------------------------
        # ATS Score
        # --------------------------------

        st.subheader(
            "ATS Score"
        )

        score = result["ats_score"]


        st.metric(
            "Resume Match Score",
            f"{score}%"
        )


        # --------------------------------
        # Similarity
        # --------------------------------

        st.subheader(
            "Semantic Similarity"
        )

        st.write(
            f"{result['similarity']}%"
        )


        # --------------------------------
        # Skills
        # --------------------------------

        col1, col2 = st.columns(2)


        with col1:

            st.subheader(
                "Matched Skills"
            )

            for skill in result["matched_skills"]:

                st.success(skill)


        with col2:

            st.subheader(
                "Missing Skills"
            )

            for skill in result["missing_skills"]:

                st.error(skill)



        # --------------------------------
        # Resume Information
        # --------------------------------

        st.subheader(
            "Extracted Resume Information"
        )


        st.json(
            result["resume_data"]
        )


        # --------------------------------
        # Gemini Feedback
        # --------------------------------

        st.subheader(
            "AI Resume Improvement Feedback"
        )


        st.markdown(
            result["feedback"]
        )