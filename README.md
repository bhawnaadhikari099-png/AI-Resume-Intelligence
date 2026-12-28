# AI Resume Intelligence

An AI-powered resume analysis and job description matching application that leverages Large Language Models (LLMs) to generate structured resume insights, identify skill gaps, and provide actionable career recommendations.

## Features

### Resume Analysis
- PDF resume text extraction.
- Candidate information and technical skills extraction.
- Education, experience, and project analysis.
- Strengths and weaknesses identification.
- Resume improvement recommendations.
- AI-generated resume quality score.

### Job Description Matching
- Required skills extraction from job descriptions.
- Matching and missing skills identification.
- Additional candidate skills analysis.
- Deterministic skill coverage score calculation.
- Personalized skill improvement recommendations.

### Technical Features
- Structured LLM responses using Pydantic.
- Role–Task–Output–Example–Fallback prompt engineering.
- Modular and reusable Python architecture.
- JSON output generation.
- Environment-based API key management.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Groq API | LLM inference |
| GPT-OSS-20B | Resume analysis and job matching |
| OpenAI SDK | API communication |
| Pydantic | Structured output validation |
| PyMuPDF | PDF text extraction |
| Python-dotenv | Environment variable management |
| uv | Dependency management |
| Git & GitHub | Version control |

## System Architecture

```mermaid
flowchart TD
    A[Resume PDF] --> B[PDF Text Extractor]
    C[Job Description] --> D[Job Matcher]
    B --> E[Resume Analyzer]
    B --> D
    F[Prompt Engineering] --> E
    F --> D
    E --> G[Groq LLM]
    D --> G
    G --> H[Pydantic Validation]
    H --> I[Resume Analysis]
    H --> J[Job Matching]
    J --> K[Skill Coverage Calculation]
    I --> L[resume_analysis
