import msgspec
from fastapi import HTTPException, Request, Response, status


async def decode_request[T](request: Request, model_type: type[T]) -> T:
    body = await request.body()
    try:
        return msgspec.json.decode(body, type=model_type)
    except msgspec.ValidationError as exc:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail=str(exc),
        ) from exc


def json_response(data: object, status_code: int = status.HTTP_200_OK) -> Response:
    return Response(
        content=msgspec.json.encode(data),
        media_type="application/json",
        status_code=status_code,
    )
