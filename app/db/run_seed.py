
import asyncio

from app.core.database import AsyncSessionLocal
from app.db.seed import seed_roles_and_permissions


async def main():

    async with AsyncSessionLocal() as db:
        await seed_roles_and_permissions(db)


if __name__ == "__main__":
    asyncio.run(main())
