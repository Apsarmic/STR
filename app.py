import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Personal Info App",
    page_icon="👤",
    layout="centered"
)

# ---------------- HEADER SECTION ----------------
st.title("👤 Personal Information App")

st.image("profile.jpg", width=150)

st.header("Apsar Mic")
st.subheader("👨‍💻 Python Developer | Student")

st.write(
    """
    I am a passionate Python developer with a strong interest in 
    web applications, data handling, and AI tools. I enjoy learning 
    new technologies and building real-world projects.
    """
)

st.divider()

# ---------------- EDUCATION SECTION ----------------
st.header("🎓 Educational Qualifications")

st.markdown(
    """
    **Bachelor of Technology (B.Tech) – Computer Science**  
    XYZ University (2020 – 2024)  
    - CGPA: 8.5  
    - Core Subjects: Python, Data Structures, DBMS, OS, AI  

    **Higher Secondary Education**  
    ABC Higher Secondary School  
    - Stream: Science (PCM)  
    - Percentage: 85%
    """
)

st.divider()

# ---------------- PROJECTS SECTION ----------------
st.header("🚀 Projects")

col1, col2 = st.columns(2)

with col1:
    st.image("project1.png", caption="Student Management System")
    st.markdown(
        """
        **Student Management System**
        - Built using Python & Streamlit
        - CRUD operations
        - Simple UI for students & admin
        """
    )

with col2:
    st.image("project2.png", caption="Sentiment Analysis App")
    st.markdown(
        """
        **Sentiment Analysis App**
        - Uses NLP concepts
        - Analyzes user text
        - Displays sentiment results
        """
    )

st.divider()

# ---------------- SKILLS SECTION ----------------
st.header("🛠️ Skills")

st.markdown(
    """
    - **Programming:** Python, Java (Basics)
    - **Web:** Streamlit, HTML, CSS
    - **Database:** MySQL
    - **Tools:** Git, VS Code
    - **Concepts:** OOP, APIs, Machine Learning Basics
    """
)

st.divider()

# ---------------- CONTACT SECTION ----------------
st.header("📞 Contact Details")

st.markdown(
    """
    📧 **Email:** apsar@example.com  
    💼 **LinkedIn:** https://linkedin.com/in/apsar  
    🐙 **GitHub:** https://github.com/apsar  
    📱 **Mobile:** +91-XXXXXXXXXX
    """
)

st.success("✅ Profile Loaded Successfully!")
