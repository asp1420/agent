from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from core.agent import run_agent
from models.request import Ask
from core.conts import AgentType
from core.conts import docs


router = APIRouter(
    prefix='/agents',
    tags=['Agent']
)


@router.post(
    '/ask',
    summary=docs.ASK_SUMMARY,
    description=docs.ASK_DESCRIPTION
)
async def ask(
    ask: Ask
) -> StreamingResponse:
    return StreamingResponse(
        run_agent(
            question=ask.question,
            agent_type=AgentType.BOT
        ),
        media_type='text/event-stream'
    )
