import pytest
import asyncio
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from solution import get_all_habits, fetch_habit_data

@pytest.mark.asyncio
async def test_concurrent_fetch():
    result = await get_all_habits([1, 2, 3])
    assert len(result) == 3
    assert result[0]["id"] == 1
