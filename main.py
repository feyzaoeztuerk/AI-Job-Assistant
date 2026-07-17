from src.job_reader import read_job
from src.skill_match import extract_skills
from src.matcher import calculate_match
from src.cover_letter import create_cover_letter
from src.cv_reader import read_cv


job = read_job("data/job.txt")
cv = read_cv("cv/cv.pdf")

print(cv)

print("==== STELLENANZEIGE ====")
print(job)

print("\n==== KI ANALYSE ====")
skills = extract_skills(job)

print("\n==== EXTRACTED SKILLS ====")
print(skills)

cover_letter = create_cover_letter(job)

print ("\==== ANSCHREIBEN ====")
print(cover_letter)

with open("output/anschreiben.txt", "w", encoding="utf-8") as file:
    file.write(cover_letter)

print("\nAnschreiben wurde in output/anschreiben.txt gespeichert.")

text = cv + "\n" + cover_letter

score, found, missing = calculate_match(text, job)

print("\n===== MATCH SCORE =====")
print(f"Übereinstimmung: {score}%")

print("\n Gefundene Skills:")
for skill in found:
    print("-", skill)

print("\n Fehlende Skills:")
if len(missing) == 0:
    print("Keine")
else:
    for skill in missing:
        print("-", skill)

