import streamlit as st
from docx import Document

st.set_page_config(page_title="Resume Builder", layout="wide")

st.title("🚀 Resume Auto Tailor Tool")

# ----------------------
# SKILL EXTRACTION
# ----------------------
def extract_skills(jd):
    skills_db = [
        "python","sql","excel","pandas","numpy",
        "machine learning","data analysis",
        "communication","teamwork"
    ]
    jd = jd.lower()
    return [s for s in skills_db if s in jd]

# ----------------------
# SUMMARY
# ----------------------
def generate_summary(skills):
    if not skills:
        return "Motivated candidate with strong learning ability."
    return f"Skilled in {', '.join(skills)} with practical experience."

# ----------------------
# DOCX CREATOR
# ----------------------
def create_docx(name, summary, skills, projects):
    doc = Document()

    doc.add_heading(name, 0)
    doc.add_heading("Summary", 1)
    doc.add_paragraph(summary)

    doc.add_heading("Skills", 1)
    doc.add_paragraph(", ".join(skills))

    doc.add_heading("Projects", 1)
    for p in projects:
        if p.strip():
            doc.add_paragraph(p, style="List Bullet")

    file_path = "resume.docx"
    doc.save(file_path)
    return file_path

# ----------------------
# UI
# ----------------------
col1, col2 = st.columns(2)

with col1:
    st.subheader("📄 Job Description")

    jd = st.text_area("Paste Job Description", height=250)
    name = st.text_input("Your Name")

    projects = st.text_area(
        "Projects (one per line)",
        "Built Python project\nCreated automation tool"
    )

    if st.button("Generate Resume"):
        skills = extract_skills(jd)
        summary = generate_summary(skills)

        st.session_state["data"] = {
            "name": name if name else "Your Name",
            "summary": summary,
            "skills": skills,
            "projects": projects.split("\n")
        }

with col2:
    st.subheader("✏️ Edit & Download")

    if "data" in st.session_state:
        d = st.session_state["data"]

        summary = st.text_area("Summary", d["summary"])
        skills = st.text_input("Skills", ", ".join(d["skills"]))
        projects = st.text_area("Projects", "\n".join(d["projects"]))

        if st.button("Download Resume"):
            file_path = create_docx(
                d["name"],
                summary,
                [s.strip() for s in skills.split(",")],
                projects.split("\n")
            )

            with open(file_path, "rb") as f:
                st.download_button(
                    "⬇️ Download DOCX",
                    f.read(),
                    file_name="resume.docx",
                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                )
    else:
        st.info("👈 Pehle Generate Resume click karo")