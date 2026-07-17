# 🤖 AI Job Assistant

An AI-powered Job Application Assistant built with **Python**, **OpenAI API**, and **Streamlit**.

The application allows users to upload their CV as a PDF, paste a job description, analyze the skill match, and automatically generate a personalized cover letter.

---

# Features
## Screenshot

![AI Job Assistant](images/screen1.PNG)

- 📄 Upload CV as PDF
- 📋 Paste any job description
- 🤖 AI-powered job description analysis
- 📊 Skill match calculation
- ✅ Display matching skills
- ❌ Display missing skills
- 📝 Automatic cover letter generation
- 💾 Save generated cover letter
- 🌐 User-friendly Streamlit web interface

---

# Technologies

- Python
- Streamlit
- OpenAI API
- PyPDF
- Git
- GitHub
- VS Code

---

# Project Structure

```
AI-Job-Assistant/
│
├── app.py
├── main.py
├── config.py
├── requirements.txt
├── README.md
│
├── data/
│   └── sample_job.txt
│
├── output/
│
└── src/
    ├── cover_letter.py
    ├── cv_reader.py
    ├── job_reader.py
    ├── matcher.py
    └── skill_match.py
```

---

# How to Run

Install the required packages:

```bash
pip install -r requirements.txt
```

Start the application:

```bash
streamlit run app.py
```

---

# Example Workflow

1. Upload your CV (PDF)
2. Paste the job description
3. Click **Analyse starten**
4. View the Match Score
5. Review detected and missing skills
6. Generate a personalized cover letter

---

# Example Output

```
Match Score: 100%

Detected Skills

✔ Python
✔ SQL
✔ Tableau
✔ Azure
✔ Git
✔ Power BI
✔ UiPath
✔ Celonis
✔ Snowflake
✔ Java
```

---

# Future Improvements

- 📄 Export cover letter as PDF
- 📊 ATS Resume Scoring
- 💬 Interview Question Generator
- 📁 Multiple CV Management
- 📈 Compare multiple job offers
- 🐳 Docker deployment

---

# Author

**Feyza Öztürk**