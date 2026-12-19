"""Student registration API."""
from fastapi import APIRouter, HTTPException, Request, Response, status
from app.core.config import settings
from app.student_registration.schemas import StudentRegistrationRequest, StudentRegistrationResponse
from app.student_registration.service import StudentRegistrationService

router = APIRouter(prefix="/student", tags=["Student Registration"])
service = StudentRegistrationService()
COOKIE_NAME = "niyukti_registration"

@router.post("/register", response_model=StudentRegistrationResponse)
async def register_student(payload: StudentRegistrationRequest, response: Response):
    token = service.new_session_token()
    student = payload.model_dump()
    try:
        service.register(token, student)
    except Exception as exc:
        raise HTTPException(status_code=503, detail="Could not save registration. Check MongoDB connection.") from exc
    response.set_cookie(
        key=COOKIE_NAME, value=token, max_age=settings.REGISTRATION_TTL_HOURS * 3600,
        httponly=True, secure=settings.SESSION_COOKIE_SECURE, samesite="lax", path="/"
    )
    return {"success": True, "message": "Registration saved. Continue to upload your resume.", "student": student}

@router.get("/context")
async def student_context(request: Request):
    token = request.cookies.get(COOKIE_NAME)
    student = service.get_student(token) if token else None
    if not student:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Student registration not found. Please register again.")
    return {"success": True, "student": student}
