from src.job_reader import read_job
from src.skill_match import analyze_job
from src.matcher import calculate_match
from src.cover_letter import create_cover_letter
from src.cv_reader import read_cv


job = read_job("data/job.txt")
cv = read_cv("cv/cv.pdf")

print(cv)

print("==== STELLENANZEIGE ====")
print(job)

print("\n==== KI ANALYSE ====")
analysis = analyze_job(job)
print(analysis)


print ("\==== ANSCHREIBEN ====")
cover_letter = create_cover_letter(job)
print(cover_letter)

with open("output/anschreiben.txt", "w", encoding="utf-8") as file:
    file.write(cover_letter)

print("\nAnschreiben wurde in output/anschreiben.txt gespeichert.")

text = cv + "\n" + cover_letter
score, found = calculate_match(text)

print("\n==== MATCH SCORE ====")
print (f"Übereinstimmung: {score}%")

print("\nGefundene Skills:")

for skill in found: 
    print("-",skill)
