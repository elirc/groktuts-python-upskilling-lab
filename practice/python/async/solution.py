import asyncio

async def fetch_habit_data(habit_id: int) -> dict:
    await asyncio.sleep(0.01)
    return {"id": habit_id, "streak": 12}

async def get_all_habits(ids: list[int]) -> list[dict]:
    tasks = [fetch_habit_data(i) for i in ids]
    return await asyncio.gather(*tasks)

async def retry_fetch(habit_id: int, retries: int = 2):
    for attempt in range(retries + 1):
        try:
            return await fetch_habit_data(habit_id)
        except Exception:
            if attempt == retries:
                raise
            await asyncio.sleep(0.01)
    return {}
