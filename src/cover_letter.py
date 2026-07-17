from openai import OpenAI
from config import client

def create_cover_letter(job_text):
    response = client.responses.create(
        model="gpt-5",
        input=f"""
        Schreibe ein profesionelles Anschreiben auf Deutsch.
        Nutze diese Informationen:
        Name: Feyza Öztürk
        Studium: Wirtschaftsinformatik
        Kenntnisse:
        - Python
        - SQL
        - Power BI
        - Tableau
        - Git
        - Azure
        - UiPath
        - Automation Anywhere
        - Celonis

        Berfuserfahrung: Data Analytics und Process Automation

        Stellenanzeige: 

        {job_text}
        """
    )
    return response.output_text