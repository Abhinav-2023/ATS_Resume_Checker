"""
ATS Resume Checker - Main Application
Developed by Abhinav Singh & Ankit Kumar
Department of Electronics and Communication Engineering, University of Delhi
"""
import traceback
import streamlit as st

from ui_components import (
    apply_modern_styles, hero_section, feature_card,
    page_header, render_suggestions_section
)
from utils.resume_analyzer import ResumeAnalyzer

# Set page config at the very beginning
st.set_page_config(page_title="ATS Resume Checker",page_icon="📄",layout="wide")

class ResumeApp:
    def __init__(self):
        """Initialize the application"""
        if 'page' not in st.session_state:
            st.session_state.page = 'home'

        if 'is_admin' not in st.session_state:
            st.session_state.is_admin = False

        self.pages = {
            "🏠 HOME": self.render_home,
            "🔍 RESUME ANALYZER": self.render_analyzer,
            "ℹ️ ABOUT": self.render_about
        }

        self.analyzer = ResumeAnalyzer()

        if 'user_id' not in st.session_state:
            st.session_state.user_id = 'default_user'

        # Load external CSS
        try:
            with open('style/style.css') as f:
                st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)
        except FileNotFoundError:
            pass  # CSS file optional

        # Load Google Fonts and Font Awesome
        st.markdown("""
            <link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700&family=Poppins:wght@400;500;600&display=swap" rel="stylesheet">
            <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.4/css/all.min.css">
        """, unsafe_allow_html=True)

    # ------------------------------------------------------------------
    # Global Styles
    # ------------------------------------------------------------------
    def apply_global_styles(self):
        st.markdown("""
        <style>
        ::-webkit-scrollbar { width: 8px; height: 8px; }
        ::-webkit-scrollbar-track { background: #1a1a1a; border-radius: 4px; }
        ::-webkit-scrollbar-thumb { background: #4CAF50; border-radius: 4px; }
        ::-webkit-scrollbar-thumb:hover { background: #45a049; }

        .main-header {
            background: linear-gradient(135deg, #4CAF50 0%, #45a049 100%);
            padding: 2rem; border-radius: 15px; margin-bottom: 2rem;
            box-shadow: 0 10px 20px rgba(0,0,0,0.2); text-align: center;
        }
        .main-header h1 { color: white; font-size: 2.5rem; font-weight: 600; margin: 0; }

        .feature-card {
            background-color: #1e1e1e; border-radius: 10px;
            padding: 20px; margin-bottom: 20px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }

        @keyframes slideIn {
            from { opacity: 0; transform: translateY(30px); }
            to   { opacity: 1; transform: translateY(0); }
        }
        .animate-slide-in { animation: slideIn 0.6s cubic-bezier(0.4, 0, 0.2, 1) forwards; }

        @media (max-width: 768px) {
            .main-header { padding: 1.5rem; }
            .main-header h1 { font-size: 2rem; }
        }
        </style>
        """, unsafe_allow_html=True)

    # ------------------------------------------------------------------
    # Footer
    # ------------------------------------------------------------------
    def add_footer(self):
        st.markdown("<hr style='margin-top: 50px; margin-bottom: 20px;'>", unsafe_allow_html=True)
        st.markdown("""
        <p style='text-align: center; color: #888888;'>
            ATS Resume Checker &nbsp;|&nbsp;
            Developed by <b>Abhinav Singh &amp; Ankit Kumar</b><br>
            Department of Electronics and Communication Engineering, University of Delhi
        </p>
        """, unsafe_allow_html=True)

    # ------------------------------------------------------------------
    # Helper
    # ------------------------------------------------------------------
    def render_empty_state(self, icon, message):
        return f"""
            <div style='text-align: center; padding: 2rem; color: #666;'>
                <i class='{icon}' style='font-size: 2rem; margin-bottom: 1rem; color: #00bfa5;'></i>
                <p style='margin: 0;'>{message}</p>
            </div>
        """

    # ------------------------------------------------------------------
    # HOME PAGE
    # ------------------------------------------------------------------
    def render_home(self):
        apply_modern_styles()

        hero_section(
            "Check how well your resume matches a job description. Get an ATS score, matched skills, and missing skills instantly."
        )

        st.markdown('<div class="feature-grid">', unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)

        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            if st.button(
                "Get Started",
                key="get_started_btn",
                help="Click to start analyzing your resume",
                type="primary",
                use_container_width=True,
            ):
                cleaned = (
                    "🔍 RESUME ANALYZER"
                    .lower()
                    .replace(" ", "_")
                    .replace("🔍", "")
                    .strip()
                )
                st.session_state.page = cleaned
                st.rerun()

    # ------------------------------------------------------------------
    # RESUME ANALYZER PAGE
    # ------------------------------------------------------------------
    def render_analyzer(self):
        apply_modern_styles()

        page_header(
            "ATS Resume Checker",
            "Upload your resume and paste a job description to check ATS compatibility."
        )

        # ── Job Description Input ──────────────────────────────────────
        job_description = st.text_area(
            "Paste the Job Description here",
            height=200,
            placeholder="Copy and paste the full job description from any job portal...",
        )

        # ── File Upload ────────────────────────────────────────────────
        uploaded_file = st.file_uploader(
            "Upload your resume (PDF or DOCX)",
            type=["pdf", "docx"],
            key="standard_file",
        )

        if not uploaded_file:
            st.markdown(
                self.render_empty_state(
                    "fas fa-cloud-upload-alt",
                    "Upload your resume to get started"
                ),
                unsafe_allow_html=True,
            )
            return  # Nothing more to show until a file is uploaded

        # ── Analyse Button ─────────────────────────────────────────────
        analyze_btn = st.button(
            "🔍 Analyse My Resume",
            type="primary",
            use_container_width=True,
            key="analyze_standard_button",
        )

        if not analyze_btn:
            return  # Wait for the user to click

        # Validate that a JD was also provided
        if not job_description.strip():
            st.warning("Please paste a job description before analysing.")
            return

        # ── Extract Text ───────────────────────────────────────────────
        with st.spinner("Reading your document..."):
            text = ""
            try:
                if uploaded_file.type == "application/pdf":
                    try:
                        text = self.analyzer.extract_text_from_pdf(uploaded_file)
                    except Exception as e:
                        st.error(f"Could not extract text from PDF: {e}")
                        return

                elif uploaded_file.type == (
                    "application/vnd.openxmlformats-officedocument"
                    ".wordprocessingml.document"
                ):
                    try:
                        text = self.analyzer.extract_text_from_docx(uploaded_file)
                    except Exception as e:
                        st.error(f"Could not extract text from DOCX: {e}")
                        return

                else:
                    text = uploaded_file.getvalue().decode(errors="replace")

                if not text or not text.strip():
                    st.error(
                        "Could not extract any text from the file. "
                        "Please try a different file."
                    )
                    return

            except Exception as e:
                st.error(f"Error reading file: {e}")
                return

        # ── Analyse ────────────────────────────────────────────────────
        with st.spinner("Analysing your resume..."):
            # Pass job_description as the role_info dict so the analyser
            # can use it for keyword matching when required_skills is empty.
            analysis = self.analyzer.analyze_resume(
                {"raw_text": text},
                {"required_skills": [], "description": job_description},
            )

            if "error" in analysis:
                st.error(analysis["error"])
                return

            if analysis.get("document_type") != "resume":
                st.error(
                    f"⚠️ This appears to be a {analysis['document_type']} "
                    "document, not a resume!"
                )
                st.warning("Please upload a proper resume for ATS analysis.")
                return

        st.snow()

        # ── Display Results ────────────────────────────────────────────
        col1, col2 = st.columns(2)

        # ─ Left column ─────────────────────────────────────────────────
        with col1:
            ats_score = analysis.get("ats_score", 0)
            score_color = (
                "#4CAF50" if ats_score >= 80
                else "#FFA500" if ats_score >= 60
                else "#FF4444"
            )
            score_status = (
                "Excellent" if ats_score >= 80
                else "Good" if ats_score >= 60
                else "Needs Improvement"
            )

            st.markdown(f"""
            <div class="feature-card">
                <h2>ATS Score</h2>
                <div style="position:relative;width:150px;height:150px;margin:0 auto;">
                    <div style="
                        position:absolute;width:150px;height:150px;border-radius:50%;
                        background:conic-gradient(
                            {score_color} 0% {ats_score}%,
                            #2c2c2c {ats_score}% 100%
                        );
                        display:flex;align-items:center;justify-content:center;">
                        <div style="
                            width:120px;height:120px;background:#1a1a1a;
                            border-radius:50%;display:flex;align-items:center;
                            justify-content:center;font-size:24px;
                            font-weight:bold;color:{score_color};">
                            {ats_score}
                        </div>
                    </div>
                </div>
                <div style="text-align:center;margin-top:10px;">
                    <span style="font-size:1.2em;color:{score_color};font-weight:bold;">
                        {score_status}
                    </span>
                </div>
            </div>
            """, unsafe_allow_html=True)

            # Skills Match
            keyword_match = analysis.get("keyword_match", {})
            missing_skills = keyword_match.get("missing_skills", [])
            found_skills   = keyword_match.get("found_skills", [])

            st.markdown('<div class="feature-card"><h2>Skills Match</h2>', unsafe_allow_html=True)
            st.metric("Keyword Match", f"{int(keyword_match.get('score', 0))}%")

            if found_skills:
                st.markdown("**Matched skills:**")
                st.markdown(", ".join(f"`{s}`" for s in found_skills))

            if missing_skills:
                st.markdown("**Missing skills:**")
                for skill in missing_skills:
                    st.markdown(f"- {skill}")

            st.markdown("</div>", unsafe_allow_html=True)

        # ─ Right column ────────────────────────────────────────────────
        with col2:
            st.markdown('<div class="feature-card"><h2>Format Analysis</h2>', unsafe_allow_html=True)
            st.metric("Format Score",  f"{int(analysis.get('format_score',  0))}%")
            st.metric("Section Score", f"{int(analysis.get('section_score', 0))}%")
            st.markdown("</div>", unsafe_allow_html=True)



    # ------------------------------------------------------------------
    # ABOUT PAGE
    # ------------------------------------------------------------------
    def render_about(self):
        apply_modern_styles()

        st.markdown("""
            <link rel="stylesheet"
                  href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
            <style>
                .profile-section, .vision-section {
                    text-align: center; padding: 2rem;
                    background: rgba(45,45,45,0.9); border-radius: 20px;
                    margin: 2rem auto; max-width: 800px;
                }
                .profile-name  { font-size: 2.5rem; color: white; margin-bottom: 0.5rem; }
                .profile-title { font-size: 1.2rem; color: #4CAF50; margin-bottom: 1.5rem; }
                .bio-text      { color: #ddd; line-height: 1.8; font-size: 1.1rem; margin-top: 2rem; }
                .vision-text   { color: #ddd; line-height: 1.8; font-size: 1.1rem; font-style: italic; }
                .vision-title  { font-size: 2rem; color: white; margin-bottom: 1rem; }
                .features-grid {
                    display: grid;
                    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
                    gap: 2rem; margin: 2rem auto; max-width: 1200px;
                }
                .about-feature-card {
                    padding: 2rem; background: rgba(45,45,45,0.9);
                    border-radius: 20px; text-align: center;
                }
                .feature-icon        { font-size: 2.5rem; color: #4CAF50; margin-bottom: 1rem; }
                .feature-title-about { font-size: 1.5rem; color: white; margin: 1rem 0; }
                .feature-desc        { color: #ddd; line-height: 1.6; }
            </style>
        """, unsafe_allow_html=True)

        st.markdown("""
            <div class="hero-section">
                <h1 class="hero-title">About ATS Resume Checker</h1>
                <p class="hero-subtitle">
                    A focused tool to help you understand and pass Applicant Tracking Systems
                </p>
            </div>
        """, unsafe_allow_html=True)

        st.markdown("""
            <div class="profile-section">
                <h2 class="profile-name">ATS Resume Checker</h2>
                <p class="profile-title">Fundamentals of Software Engineering Project</p>
                <p class="bio-text">
                    Developed by <b>Abhinav Singh &amp; Ankit Kumar</b><br>
                    Department of Electronics and Communication Engineering<br>
                    Faculty of Technology, University of Delhi<br><br>
                    This system simulates how Applicant Tracking Systems evaluate resumes,
                    helping students and job seekers understand automated resume screening.
                    Upload your resume and paste a job description to receive an ATS score,
                    keyword match analysis, missing skills, and formatting suggestions — all
                    processed in-memory with no data stored.
                </p>
            </div>
        """, unsafe_allow_html=True)

        st.markdown("""
            <div class="vision-section">
                <i class="fas fa-lightbulb"
                   style="font-size:2.5rem;color:#4CAF50;margin-bottom:1rem;"></i>
                <h2 class="vision-title">Our Goal</h2>
                <p class="vision-text">
                    "To help every job seeker understand how automated screening systems
                    evaluate resumes, and to bridge the gap between a well-written resume
                    and one that successfully passes ATS filters."
                </p>
            </div>
        """, unsafe_allow_html=True)

        st.markdown("""
            <div class="features-grid">
                <div class="about-feature-card">
                    <i class="fas fa-search feature-icon"></i>
                    <h3 class="feature-title-about">Keyword Matching</h3>
                    <p class="feature-desc">
                        Compares your resume skills against job description requirements
                        to identify exactly what is present and what is missing.
                    </p>
                </div>
                <div class="about-feature-card">
                    <i class="fas fa-chart-line feature-icon"></i>
                    <h3 class="feature-title-about">Semantic Similarity</h3>
                    <p class="feature-desc">
                        Uses TF-IDF cosine similarity to measure how well your overall
                        resume content aligns with the job description.
                    </p>
                </div>
                <div class="about-feature-card">
                    <i class="fas fa-shield-alt feature-icon"></i>
                    <h3 class="feature-title-about">Privacy First</h3>
                    <p class="feature-desc">
                        Your resume is processed entirely in memory and is never stored
                        permanently on any server.
                    </p>
                </div>
            </div>
        """, unsafe_allow_html=True)

    # ------------------------------------------------------------------
    # MAIN
    # ------------------------------------------------------------------
    def main(self):
        self.apply_global_styles()

        with st.sidebar:
            st.title("ATS Resume Checker")
            st.markdown("---")

            for page_name in self.pages.keys():
                if st.button(page_name, use_container_width=True):
                    cleaned = (
                        page_name.lower()
                        .replace(" ", "_")
                        .replace("🏠", "").replace("🔍", "").replace("ℹ️", "")
                        .strip()
                    )
                    st.session_state.page = cleaned
                    st.rerun()

            st.markdown("<br><br>", unsafe_allow_html=True)
            st.markdown("---")
            st.markdown("""
            <p style='color:#888;font-size:12px;text-align:center;'>
                Developed by<br>
                <b>Abhinav Singh &amp; Ankit Kumar</b><br>
                University of Delhi
            </p>
            """, unsafe_allow_html=True)

        if "initial_load" not in st.session_state:
            st.session_state.initial_load = True
            st.session_state.page = "home"
            st.rerun()

        current_page = st.session_state.get("page", "home")

        page_mapping = {
            name.lower()
            .replace(" ", "_")
            .replace("🏠", "").replace("🔍", "").replace("ℹ️", "")
            .strip(): name
            for name in self.pages.keys()
        }

        if current_page in page_mapping:
            self.pages[page_mapping[current_page]]()
        else:
            self.render_home()

        self.add_footer()


if __name__ == "__main__":
    app = ResumeApp()
    app.main()
