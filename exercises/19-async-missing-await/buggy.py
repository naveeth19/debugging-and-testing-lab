import asyncio

async def save_all(items, save):
    done = []

    async def one(item):
        await save(item)
        done.append(item)

    for item in items:
        asyncio.create_task(one(item))
    return len(done)
