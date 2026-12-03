import asyncio

async def save_all(items, save):
    await asyncio.gather(*(save(item) for item in items))
    return len(items)
