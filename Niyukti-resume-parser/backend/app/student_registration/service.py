"""Registration/session orchestration."""
import hashlib
import secrets
from app.student_registration.repository import StudentRegistrationRepository

class StudentRegistrationService:
    def __init__(self, repository=None):
        self.repository = repository or StudentRegistrationRepository()

    @staticmethod
    def new_session_token() -> str:
        return secrets.token_urlsafe(32)

    @staticmethod
    def hash_token(token: str) -> str:
        return hashlib.sha256(token.encode("utf-8")).hexdigest()

    def register(self, token: str, student: dict) -> None:
        self.repository.create(self.hash_token(token), student)

    def get_student(self, token: str):
        if not token:
            return None
        return self.repository.get(self.hash_token(token))
