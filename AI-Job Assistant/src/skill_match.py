from config import client

def analyze_job(job_text):
    response = client.responses.create(
        model="gpt-5",
        input=f"""
        Analysiere diese Stellenanzeige.

        Gib zurück:
        -wichtigste Skills
        -Programmiersprachen
        -Cloud Technologien
        -Soft Skills

        Stellenanzeige:

        {job_text}
        """
    )
    return response.output_text