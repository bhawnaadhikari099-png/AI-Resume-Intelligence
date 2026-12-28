from config import client, model
from schemas import ResumeAnalysis
from prompts import get_resume_messages


def analyze_resume(resume_text: str) -> ResumeAnalysis:

    messages = get_resume_messages(resume_text)

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        response_format={"type": "json_object"}
    )

    raw_response = response.choices[0].message.content

    result = ResumeAnalysis.model_validate_json(
        raw_response
    )

    return result