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
    I --> L[resume_analysis.json]
    K --> M[job_matching.json]
```

## Project Structure

```text
AI-Resume-Intelligence/
├── ResumeParser.py
├── ResumeAnalyzer.py
├── JobMatcher.py
├── config.py
├── schemas.py
├── prompts.py
├── src/
│   └── pdfExtractor.py
├── jobdescription.txt
├── .env.example
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/bhawnaadhikari099-png/AI-Resume-Intelligence.git
cd AI-Resume-Intelligence
```

### 2. Install dependencies

Ensure Python and uv are installed.

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file in the project directory.

```env
GROQ_API_KEY=your_api_key_here
```

Get your API key from the [Groq Console](https://console.groq.com/keys).

### 4. Prepare input files

- Place a resume PDF in the project directory.
- Add or update the target job description in `jobdescription.txt`.

### 5. Run the application

```bash
uv run ResumeParser.py
```

Enter the resume PDF filename when prompted.

## Example Job Matching Output

```json
{
    "job_title": "AI Engineer Intern",
    "required_skills": [
        "Python",
        "SQL",
        "FastAPI",
        "Docker",
        "Machine Learning"
    ],
    "matching_skills": [
        "Python",
        "SQL",
        "FastAPI"
    ],
    "missing_skills": [
        "Docker",
        "Machine Learning"
    ],
    "additional_skills": ["Java"],
    "match_score": 60.0,
    "recommendations": [
        "Learn Docker fundamentals.",
        "Build a Machine Learning project."
    ]
}
```

## Match Score Calculation

The application calculates required-skills coverage using:

**Match Score = (Matching Required Skills / Total Required Skills) × 100**

The calculation is performed using Python rather than relying on an LLM-generated percentage.

The score represents required-skills coverage and is not an official ATS score or a prediction of hiring success.

## Generated Outputs

- `resume_analysis.json` — Structured resume analysis.
- `job_matching.json` — Job compatibility insights and skill gap analysis.

## Privacy and Security

- API keys are managed using environment variables.
- Personal resume PDFs and generated JSON files are excluded from version control.
- Resume and job description text are transmitted to the Groq API for processing.
- Users should only process resumes they own or have permission to analyze.
- AI-generated results may contain inaccuracies and should be reviewed manually.

## Future Roadmap

- [x] PDF text extraction
- [x] LLM integration
- [x] Structured output validation
- [x] Resume analysis
- [x] Job description matching
- [x] Skill gap analysis
- [x] Modular architecture
- [ ] Text embeddings
- [ ] Cosine similarity
- [ ] Semantic job matching
- [ ] Qdrant vector database integration
- [ ] Multiple job recommendations
- [ ] FastAPI backend
- [ ] React frontend
- [ ] Automated testing
- [ ] Deployment

## Author

**Bhawna Adhikari**

Computer Science and Engineering Student

Exploring Artificial Intelligence, Generative AI, LLMs, and Backend Development.

[GitHub Profile](https://github.com/bhawnaadhikari099-png)

---

Built as a hands-on AI engineering project to explore practical LLM integration, structured data processing, and intelligent resume analysis.v
