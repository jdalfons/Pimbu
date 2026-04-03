# Pydantic class for the CV data structure, includes all the fields that the CV should have, such as name, contact information, education, experience, skills, etc.

from pydantic import BaseModel
from typing import List, Optional


class PersonalInfo(BaseModel):
    name: str
    title: str


class Experience(BaseModel):
    company: str
    location: str
    role: str
    dates: str
    highlights: List[str]


class Education(BaseModel):
    institution: str
    location: str
    degree: str
    dates: str


class Skill(BaseModel):
    category: str
    items: str


class CVData(BaseModel):
    personal_info: PersonalInfo
    profile: str
    experience: List[Experience]
    education: List[Education]
    skills: List[Skill]


# Example usage:
# import json
# with open('path/to/cv_data.json') as f:
#     data = json.load(f)
#     cv = CVData(**data)  # Validates and parses the JSON
#     print(cv.personal_info.name)  # Access validated data
    