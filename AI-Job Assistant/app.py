import streamlit as st
import streamlit as st
from src.cover_letter import create_cover_letter
from src.skill_match import extract_skills
from src.matcher import calculate_match
from src.cv_reader import read_cv

st.set_page_config(page_title="AI Job Assistant", page_icon="🤖")

st.title("🤖 AI Job Assistant")
st.caption("Analysiere Stellenanzeigen, ermittle den Match Score und erstelle automatisch ein Anschreiben mit KI.")

st.write("Willkommen! Diese App analysiert Stellenanzeigen und erstellt ein Anschreiben.")
uploaded_cv = st.file_uploader("📄 Lebenslauf (PDF)", type="pdf")

job = st.text_area("📋 Stellenanzeige", height=300)

if st.button("Analyse starten"):

    if uploaded_cv is None:
        st.error("Bitte lade deinen Lebenslauf als PDF hoch.")

    elif job.strip() == "":
        st.error("Bitte füge eine Stellenanzeige ein.")

    else:
        cv = read_cv(uploaded_cv)

        cover_letter = create_cover_letter(job)

        text = cv + "\n" + cover_letter

        score, found, missing = calculate_match(text, job)

        st.subheader("📊 Match Score")
        st.write(f"**{score}%**")

        st.subheader("✅ Gefundene Skills")
        for skill in found:
            st.write(f"• {skill}")

        st.subheader("❌ Fehlende Skills")
        if missing:
            for skill in missing:
                st.write(f"• {skill}")
        else:
            st.success("Keine fehlenden Skills 🎉")

        st.subheader("📝 Anschreiben")
        st.text_area(
            "Generiertes Anschreiben",
            cover_letter,
            height=350
        )
        st.download_button(
            label="📥 Anschreiben herunterladen",
            data=cover_letter,
            file_name="cover_letter.txt",
            mime="text/plain"
        )