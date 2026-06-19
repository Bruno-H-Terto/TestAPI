from fastapi import APIRouter, BackgroundTasks, Request, status

from app.api.msgspec_http import decode_request, json_response
from app.ports.application_model import PlanCreate

router = APIRouter()


@router.post("/plans")
async def create_plan(request: Request, background_tasks: BackgroundTasks):
    data = await decode_request(request, PlanCreate)
    plan = request.app.state.plan_service.create_plan(data)
    background_tasks.add_task(request.app.state.plan_service.execute_plan, plan)
    response = request.app.state.plan_service.plan_response(plan)

    return json_response(response, status.HTTP_201_CREATED)
