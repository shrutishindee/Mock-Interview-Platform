from typing import Literal
from pydantic import BaseModel, ConfigDict


class JobProfile(BaseModel):
    model_config = ConfigDict(extra="forbid")  # no unexpected extra fields allowed

    job_title: str
    experience_level: Literal["junior", "mid", "senior", "not_specified"]
    required_skills: list[str]
    nice_to_have_skills: list[str]


class CandidateProfile(BaseModel):
    model_config = ConfigDict(extra="forbid")
    current_title: str  # most recent job title, or "not_specified"
    experience_level: Literal["junior", "mid", "senior", "not_specified"]
    skills: list[str]