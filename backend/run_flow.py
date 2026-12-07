from pathlib import Path

from llm import extract_structured
from models import CandidateProfile, JobProfile
from pdf_reader import PdfReadError, read_pdf_text

DATA_DIR = Path(__file__).resolve().parent.parent / "dum_data"

RESUME_PROMPT = (
    "Extract structured information from a candidate's resume. "
    "Use only information that appears in the text. "
    "List every programming language, framework, database, tool and cloud service mentioned. "
    "Set experience_level from stated years or seniority; use not_specified if unclear."
)
JOB_PROMPT = (
    "Extract structured information from job descriptions. "
    "Use only information that appears in the text. "
    "List each skill as a short name (e.g. 'Java', 'REST APIs', 'Git'), not a sentence. "
    "Put soft skills like communication in neither list."
)


def choose(label: str, files: list[Path]) -> Path:
    print(f"\nChoose a {label}:")
    for i, f in enumerate(files, 1):
        print(f"  {i}. {f.name}")
    while True:
        answer = input("Number: ").strip()
        if answer.isdigit() and 1 <= int(answer) <= len(files):
            return files[int(answer) - 1]
        print(f"Enter a number from 1 to {len(files)}.")


def main() -> None:
    resumes = sorted(DATA_DIR.glob("*.pdf"))
    jobs = sorted(DATA_DIR.glob("*.txt"))
    if not resumes or not jobs:
        raise SystemExit(f"Need at least one .pdf and one .txt in {DATA_DIR}")

    resume_path = choose("resume", resumes)
    job_path = choose("job description", jobs)

    print(f"\n[1/2] Reading resume: {resume_path.name}")
    try:
        resume_text = read_pdf_text(str(resume_path))
    except PdfReadError as e:
        raise SystemExit(str(e))
    print(f"      {len(resume_text)} characters extracted")

    job_text = job_path.read_text(encoding="utf-8").strip()
    if not job_text:
        raise SystemExit("Job description file is empty.")

    print("[2/2] Extracting profiles with the LLM...")
    candidate = extract_structured(CandidateProfile, RESUME_PROMPT, resume_text)
    job = extract_structured(JobProfile, JOB_PROMPT, job_text)

    print("\n=== Candidate profile ===")
    print(candidate.model_dump_json(indent=2))
    print("\n=== Job profile ===")
    print(job.model_dump_json(indent=2))

    have = {s.lower() for s in candidate.skills}
    missing = [s for s in job.required_skills if s.lower() not in have]
    print("\n=== Quick comparison ===")
    print("Required skills the resume does not list:", missing or "none")


if __name__ == "__main__":
    main()
