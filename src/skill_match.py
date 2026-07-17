from openai import OpenAI
from config import client


def extract_skills(job_text):
    prompt = f"""
    Read the following job advertisement.

    Extract only the required technical skills.

    Return only a Python list.

    Example:
    ["Python", "SQL", "Power BI", "Azure"]

    Job Advertisement:
    {job_text}
    """

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return eval(response.choices[0].message.content)