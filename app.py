import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Akash Mandali | AI Portfolio",
    page_icon="🚀",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

/* Main Background */
.stApp {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
    color: white;
    font-family: 'Segoe UI', sans-serif;
}

/* Headings */
h1, h2, h3 {
    color: #00ffd5;
}

/* Glass Card */
.glass {
    background: rgba(255, 255, 255, 0.12);
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    border-radius: 16px;
    padding: 25px;
    margin-bottom: 20px;
    box-shadow: 0 8px 32px rgba(0,0,0,0.35);
    transition: transform 0.3s ease;
}

.glass:hover {
    transform: translateY(-8px);
}

/* Skill Badge */
.skill {
    display: inline-block;
    padding: 8px 14px;
    margin: 6px;
    border-radius: 20px;
    background: linear-gradient(45deg, #00ffd5, #00bfa6);
    color: black;
    font-weight: 600;
}

/* Timeline */
.timeline {
    border-left: 3px solid #00ffd5;
    padding-left: 20px;
    margin-left: 10px;
}

/* Footer */
.footer {
    text-align: center;
    opacity: 0.8;
    margin-top: 30px;
}

/* Hide Streamlit Branding */
#MainMenu, footer, header {visibility: hidden;}

</style>
""", unsafe_allow_html=True)

# ---------------- HERO SECTION ----------------
st.markdown("""
<div class="glass">
<h1>👋 Akash Mandali</h1>
<h3>AI • Machine Learning • Data Science Engineer</h3>
<p>
B.Tech CSE student with strong hands-on experience in real-world ML systems,
data analytics, and AI-powered applications.
</p>
</div>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.markdown("## 🚀 Navigation")
section = st.sidebar.radio(
    "",
    ["About", "Skills", "Projects", "Experience", "Education", "Certifications", "Contact"]
)

# ---------------- ABOUT ----------------
if section == "About":
    st.markdown("""
    <div class="glass">
    <h2>🙋 About Me</h2>
    <p>
    I am a Computer Science Engineering student from JNTUA College of Engineering, Pulivendula.
    I specialize in Machine Learning and Data Science with internship experience under IBM
    programs and multiple deployed projects.
    </p>
    </div>
    """, unsafe_allow_html=True)

# ---------------- SKILLS ----------------
elif section == "Skills":
    st.markdown("""
    <div class="glass">
    <h2>🛠 Technical Skills</h2>

    <h4>Programming</h4>
    <span class="skill">Python</span>
    <span class="skill">SQL</span>

    <h4>Machine Learning</h4>
    <span class="skill">Regression</span>
    <span class="skill">Classification</span>
    <span class="skill">XGBoost</span>
    <span class="skill">Random Forest</span>
    <span class="skill">Scikit-learn</span>

    <h4>Data & Tools</h4>
    <span class="skill">NumPy</span>
    <span class="skill">Pandas</span>
    <span class="skill">Matplotlib</span>
    <span class="skill">Seaborn</span>
    <span class="skill">Tableau</span>
    <span class="skill">Power BI</span>
    <span class="skill">MySQL</span>
    </div>
    """, unsafe_allow_html=True)

# ---------------- PROJECTS ----------------
elif section == "Projects":
    st.markdown("""
    <div class="glass">
    <h2>🚀 Projects</h2>

    <h4>🚦 TrafficTelligence – Traffic Volume Prediction</h4>
    <p>
    Built XGBoost-based ML model using 6 key features with 95% accuracy.
    Deployed using Flask for real-time predictions.
    </p>

    <h4>💳 Real-Time Credit Card Fraud Detection</h4>
    <p>
    Logistic Regression model integrated with Streamlit dashboard.
    Feature scaling and engineering improved real-world performance.
    </p>

    <h4>🍽 Restaurant Order Data Analysis</h4>
    <p>
    EDA using Pandas & Seaborn to identify peak hours,
    top-selling items, and revenue trends.
    </p>
    </div>
    """, unsafe_allow_html=True)

# ---------------- EXPERIENCE ----------------
elif section == "Experience":
    st.markdown("""
    <div class="glass timeline">
    <h2>💼 Experience</h2>

    <h4>AI ML Intern – SmartBridge (IBM Program)</h4>
    <p>May 2025 – July 2025</p>
    <ul>
        <li>Built Traffic Volume Prediction System</li>
        <li>Achieved 95% accuracy using ensemble ML models</li>
        <li>Deployed solution using Flask</li>
    </ul>

    <h4>Data Science Intern – CodeTech</h4>
    <p>Sept 2024 – Oct 2024</p>
    <ul>
        <li>Performed EDA and data preprocessing</li>
        <li>Built fraud detection & recommendation models</li>
        <li>Created visual dashboards using Power BI</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)

# ---------------- EDUCATION ----------------
elif section == "Education":
    st.markdown("""
    <div class="glass">
    <h2>🎓 Education</h2>

    <p><b>B.Tech – Computer Science Engineering</b><br>
    JNTUA College of Engineering, Pulivendula<br>
    CGPA: 8.3 (2022 – 2026)</p>

    <p><b>Intermediate</b><br>
    APRJC Nagarjuna Sagar – 96.9%</p>

    <p><b>SSC</b><br>
    Sri Satya Sai EM School – GPA 9.7</p>
    </div>
    """, unsafe_allow_html=True)

# ---------------- CERTIFICATIONS ----------------
elif section == "Certifications":
    st.markdown("""
    <div class="glass">
    <h2>📜 Certifications</h2>
    <ul>
        <li>SmartBridge – Artificial Intelligence & Machine Learning</li>
        <li>IBM Certification – Data Science</li>
        <li>IBM Certification – Machine Learning</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)

# ---------------- CONTACT ----------------
elif section == "Contact":
    st.markdown("""
    <div class="glass">
    <h2>📬 Contact</h2>
    <p>
    📧 akashmandala921@gmail.com<br>
    📱 +91 7601074155<br>
    📍 Nellore, Andhra Pradesh<br><br>

    🔗 <a href="https://www.linkedin.com/in/akash-mandali-a6b610288/" target="_blank">LinkedIn</a><br>
    🐙 <a href="https://github.com/akashmandala" target="_blank">GitHub</a>
    </p>
    </div>
    """, unsafe_allow_html=True)

# ---------------- FOOTER ----------------
st.markdown("""
<div class="footer">
© 2025 Akash Mandali • Built with Streamlit 🚀
</div>
""", unsafe_allow_html=True)
