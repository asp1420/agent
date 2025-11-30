import asyncio
import httpx
from rich.console import Console
from prompt_toolkit import PromptSession

console = Console()
session = PromptSession()

API_URL = "http://127.0.0.1:8000/agents/ask"


async def ask_agent(question: str) -> None:
    async with httpx.AsyncClient(timeout=None) as client:
        async with client.stream(
            "POST",
            API_URL,
            json={"question": question},
            headers={"accept": "text/event-stream"}
        ) as response:

            async for chunk in response.aiter_text():
                console.print(chunk, end="")


async def main() -> None:
    console.print("[bold cyan]CLI Agent Chat[/bold cyan]")
    while True:
        q = await session.prompt_async("> ")
        if q in ("exit", "quit"):
            break

        console.print("[green]Agent:[/green] ", end="")
        await ask_agent(q)
        print()


if __name__ == "__main__":
    asyncio.run(main())
