"""Temporary MongoDB storage for registrations awaiting resume parsing."""
from datetime import datetime, timedelta, timezone
from typing import Optional
from pymongo.collection import Collection
from app.core.config import settings
from app.core.database import get_collection

class StudentRegistrationRepository:
    def collection(self) -> Collection:
        coll = get_collection(settings.STUDENT_REGISTRATION_COLLECTION)
        coll.create_index("expires_at", expireAfterSeconds=0)
        return coll

    def create(self, session_hash: str, student: dict) -> None:
        now = datetime.now(timezone.utc)
        expires = now + timedelta(hours=settings.REGISTRATION_TTL_HOURS)
        self.collection().update_one(
            {"_id": session_hash},
            {"$set": {"student_details": student, "created_at": now, "expires_at": expires, "completed": False}},
            upsert=True,
        )

    def get(self, session_hash: str) -> Optional[dict]:
        doc = self.collection().find_one({"_id": session_hash, "expires_at": {"$gt": datetime.now(timezone.utc)}})
        return doc.get("student_details") if doc else None
