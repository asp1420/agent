from fastapi import APIRouter
from fastapi.responses import RedirectResponse
from core.messages import response
from core.conts import docs


router = APIRouter(
    tags=['Alive']
)


@router.get(
    '/',
    summary=docs.ROOT_SUMMARY,
    description=docs.ROOT_DESCRIPTION
)
async def root() -> RedirectResponse:
    return RedirectResponse(url='/redoc')


@router.get(
    '/alive',
    summary=docs.ALIVE_SUMMARY,
    description=docs.ALIVE_DESCRIPTION
)
async def alive() -> dict[str, str]:
    return {'response': response.ALIVE}
