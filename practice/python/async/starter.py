import asyncio

async def fetch_habit_data(habit_id: int) -> dict:
    """Simulate async API call"""
    await asyncio.sleep(0.01)
    return {"id": habit_id, "streak": 12}

async def get_all_habits(ids: list[int]) -> list[dict]:
    """TODO: fetch concurrently"""
    return []

async def retry_fetch(habit_id: int, retries: int = 2):
    """TODO: retry on failure"""
    return await fetch_habit_data(habit_id)
