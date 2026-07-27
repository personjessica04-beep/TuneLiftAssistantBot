import asyncio

from aiogram import Bot, Dispatcher

from config import BOT_TOKEN

# Routers
from handlers.start import router as start_router
from handlers.submit import router as submit_router
from handlers.admin import router as admin_router

# Scheduler
from scheduler import start_scheduler

# Database
from database.database import initialize_database


bot = Bot(token=BOT_TOKEN)

dp = Dispatcher()


# ===========================
# Register Routers
# ===========================

dp.include_router(start_router)
dp.include_router(submit_router)
dp.include_router(admin_router)


async def main():

    print("=" * 50)
    print("🎵 TuneLift Assistant Bot")
    print("=" * 50)

    # Initialize SQLite database
    initialize_database()

    # Start scheduler
    start_scheduler(bot)

    print("✅ Database Connected")
    print("✅ Scheduler Started")
    print("✅ Bot Started Successfully")
    print("=" * 50)

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())