from pathlib import Path
from pydantic import ValidationError
from pdfExtractor import extract_pdf_text
from ResumeAnalyzer import analyze_resume
from JobMatcher import match_job


def main():

    # Extract resume text
    filename = input("Enter resume PDF name: ")

    pdf_path = Path(__file__).parent / filename

    resume_text = extract_pdf_text(pdf_path)

    # Read job description
    jd_path = Path(__file__).parent / "jobdescription.txt"

    if not jd_path.is_file():
        raise FileNotFoundError("Job description not found")

    job_description = jd_path.read_text(encoding="utf-8")

    if not job_description.strip():
        raise ValueError("Job description is empty")

    # Resume analysis
    try:
        result = analyze_resume(resume_text)

        print("\n========== RESUME ANALYSIS ==========\n")

        print(result.model_dump_json(indent=4))

        output_path = Path(__file__).parent / "resume_analysis.json"

        output_path.write_text(
            result.model_dump_json(indent=4),
            encoding="utf-8"
        )

    except ValidationError as e:
        print("Invalid resume analysis response")
        print(e)

    # Job matching
    try:
        job_result = match_job(
            resume_text,
            job_description
        )

        print("\n========== JOB MATCHING ==========\n")

        print(job_result.model_dump_json(indent=4))

        output_path = Path(__file__).parent / "job_matching.json"

        output_path.write_text(
            job_result.model_dump_json(indent=4),
            encoding="utf-8"
        )

    except ValidationError as e:
        print("Invalid job matching response")
        print(e)


if __name__ == "__main__":
    main()