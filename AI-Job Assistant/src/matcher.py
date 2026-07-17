def calculate_match(text):
    print(text)      # <-- HIER hinzufügen

    skills = [
        "Python",
        "SQL",
        "Tableau",
        "Azure",
        "Git",
        "Power BI",
        "UiPath",
        "Celonis",
        "Robotic Process Automation",
        "Snowflake",
        "Java"
    ]

    found = []

    for skill in skills:
        if skill.lower() in text.lower():
            print("Gefunden:", skill)
            found.append(skill)

    score = round(len(found) / len(skills) * 100)
    return score, found