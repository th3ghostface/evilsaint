import asyncio
import subprocess


async def delay(seconds: float):
    await asyncio.sleep(seconds)


def clean_terminal():
    subprocess.run(["clear"], check=False)
