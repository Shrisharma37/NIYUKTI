"""Validated student registration payloads."""
from pydantic import BaseModel, Field, field_validator
from typing import Optional

class StudentRegistrationRequest(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    enrollment: str = Field(..., min_length=3, max_length=40)
    branch: str = Field(..., min_length=2, max_length=80)
    college: str = Field(..., min_length=2, max_length=150)
    course: str = Field(..., min_length=2, max_length=80)
    graduation_year: int = Field(..., ge=2020, le=2045)
    cgpa: float = Field(..., ge=0, le=10)
    backlogs: int = Field(..., ge=0, le=50)

    @field_validator("name", "enrollment", "branch", "college", "course")
    @classmethod
    def strip_text(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("This field cannot be empty.")
        return value

    @field_validator("cgpa")
    @classmethod
    def round_cgpa(cls, value: float) -> float:
        return round(value, 2)

class StudentRegistrationResponse(BaseModel):
    success: bool = True
    message: str
    student: dict
