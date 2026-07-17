# AI Job Assistant

An AI-powered job application assistant built with Python and the OpenAI API.

The application analyzes job descriptions, compares them with a candidate's CV, calculates a skill match, and generates a tailored cover letter automatically.

---

## Features

- Read job descriptions from text files
- Read CVs from PDF files
- Analyze job requirements using OpenAI
- Generate personalized cover letters
- Calculate skill match percentage
- Display detected skills
- Save generated cover letters

---

## Technologies

- Python
- OpenAI API
- PyPDF
- Git
- VS Code

---

## Project Structure

```
AI-Job-Assistant/
│
├── cv/
│   └── cv.pdf
│
├── data/
│   └── job.txt
│
├── output/
│   └── cover_letter.txt
│
├── src/
│   ├── cover_letter.py
│   ├── cv_reader.py
│   ├── job_reader.py
│   ├── matcher.py
│   └── skill_match.py
│
├── config.py
├── main.py
├── requirements.txt
└── README.md
```

---

## Example Output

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

## Future Improvements

- Streamlit web interface
- ATS resume scoring
- Automatic skill extraction
- Interview question generator
- Multi-job comparison

---

## Author

Feyza Öztürk