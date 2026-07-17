from src.skill_match import extract_skills


def calculate_match(text, job_text):

    skills = extract_skills(job_text)

    found = []

    for skill in skills:
        if skill.lower() in text.lower():
            found.append(skill)

    if len(skills) == 0:
        score = 0
    else:
        score = round(len(found) / len(skills) * 100)

    missing = [skill for skill in skills if skill not in found]

    return score, found, missing