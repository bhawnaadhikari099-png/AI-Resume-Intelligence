# AI Resume Intelligence

An AI-powered resume parsing and analysis tool that extracts structured information from PDF resumes and provides actionable feedback using Large Language Models (LLMs).

## Features

- PDF resume text extraction
- AI-powered resume analysis
- Structured JSON output
- Candidate skills and education extraction
- Project and experience extraction
- Strengths and weaknesses identification
- Personalized resume improvement suggestions
- Resume quality scoring
- Structured data validation using Pydantic

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Groq API | LLM inference |
| GPT-OSS-20B | Resume analysis |
| OpenAI SDK | LLM API integration |
| PyMuPDF | PDF text extraction |
| Pydantic | Data validation |
| Python-dotenv | Environment variable management |
| uv | Dependency management |

## System Architecture

```mermaid
flowchart TD
    A[Resume PDF] --> B[PyMuPDF Text Extraction]
    B --> C[Prompt Engineering]
    C --> D[Groq LLM API]
    D --> E[Structured JSON Response]
    E --> F[Pydantic Validation]
    F --> G[Resume Analysis]
```

## Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-Resume-Intelligence.git
cd AI-Resume-Intelligence
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file using `.env.example` as a reference.

```env
GROQ_API_KEY=your_api_key_here
```

### 4. Add a resume

Place a sample PDF named `resume.pdf` in the project directory.

### 5. Run the application

```bash
uv run ResumeParser.py
```

## Future Enhancements

- [ ] Resume and job description matching
- [ ] ATS-style keyword analysis
- [ ] Missing skills identification
- [ ] Semantic matching using embeddings
- [ ] Qdrant vector database integration
- [ ] FastAPI backend
- [ ] React frontend
- [ ] Application deployment

## Privacy and Limitations

Resume text is processed using an external LLM API. Use synthetic or authorized resumes for testing. API keys and private resume files are excluded from version control.

The resume quality score is an AI-generated assessment, not a certified ATS score or hiring decision.

## Project Status

Currently under active development as part of my AI Engineering learning journey.
