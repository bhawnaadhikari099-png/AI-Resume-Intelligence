from config import client, model
from schemas import JobMatch
from prompts import get_job_messages


def match_job(
    resume_text: str,
    job_description: str
) -> JobMatch:

    # Generate messages
    messages = get_job_messages(
        resume_text,
        job_description
    )

    # API call
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        response_format={"type": "json_object"}
    )

    # Extract response
    raw_response = response.choices[0].message.content

    # Pydantic validation
    result = JobMatch.model_validate_json(raw_response)

    # Normalize required skills
    required = {
        skill.strip().casefold()
        for skill in result.required_skills
        if skill.strip()
    }

    # Normalize matching skills
    matching = {
        skill.strip().casefold()
        for skill in result.matching_skills
        if skill.strip()
    }

    # Count only required skills
    matching = matching.intersection(required)

    # Calculate match score
    if len(required) > 0:
        result.match_score = round(
            (len(matching) / len(required)) * 100,
            2
        )
    else:
        result.match_score = 0

    return result