from fastapi import APIRouter, Request, status

from app.api.msgspec_http import decode_request, json_response
from app.ports.application_model import SessionCreate

router = APIRouter()


@router.post("/sessions")
async def create_session(request: Request):
    data = await decode_request(request, SessionCreate)
    session = request.app.state.session_use_case.create_session(data)

    return json_response(session, status.HTTP_201_CREATED)
