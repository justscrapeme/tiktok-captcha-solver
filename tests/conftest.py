from typing import AsyncGenerator

import pytest_asyncio

from tiktok_captcha import TikTokCaptchaSolver

from .settings import RAPID_API_KEY


@pytest_asyncio.fixture(scope="session")
async def solver() -> AsyncGenerator[TikTokCaptchaSolver, None]:
    yield TikTokCaptchaSolver(rapid_api_key=RAPID_API_KEY)
