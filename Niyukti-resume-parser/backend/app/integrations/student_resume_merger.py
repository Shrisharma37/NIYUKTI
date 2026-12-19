"""Combines manually supplied student details with parser output without overwriting it."""
from copy import deepcopy

def merge_student_and_resume(student_details: dict, extracted_resume: dict) -> dict:
    return {
        "student_details": deepcopy(student_details),
        "extracted_resume": deepcopy(extracted_resume),
    }
