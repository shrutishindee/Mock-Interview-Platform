import sys

from llm import extract_structured
from models import CandidateProfile
from pdf_reader import PdfReadError, read_pdf_text

SYSTEM_PROMPT = (
    "Extract structured information from a candidate's resume. "
    "Use only information that appears in the text. "
    "Set experience_level from stated years or seniority; use not_specified if unclear."
)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python extract_resume.py <resume.pdf>")
    try:
        resume_text = read_pdf_text(sys.argv[1])
    except PdfReadError as e:
        sys.exit(str(e))
    profile = extract_structured(CandidateProfile, SYSTEM_PROMPT, resume_text)
    print(profile.model_dump_json(indent=2))
