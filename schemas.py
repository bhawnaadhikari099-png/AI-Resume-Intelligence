from pydantic import BaseModel, Field


class ResumeAnalysis(BaseModel):
    name: str | None
    summary: str
    skills: list[str]
    education: list[str]
    projects: list[str]
    experience: list[str]
    strengths: list[str]
    weaknesses: list[str]
    improvements: list[str]
    score: int = Field(ge=0, le=100)


class JobMatch(BaseModel):
    job_title: str
    required_skills: list[str]
    matching_skills: list[str]
    missing_skills: list[str]
    additional_skills: list[str]
    match_score: float = Field(ge=0, le=100)
    recommendations: list[str]