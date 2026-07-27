import random
from datetime import datetime
from zoneinfo import ZoneInfo

from apscheduler.schedulers.asyncio import AsyncIOScheduler

from handlers.content.monday import POSTS as MONDAY_POSTS
from handlers.content.tuesday import POSTS as TUESDAY_POSTS
from handlers.content.wednesday import POSTS as WEDNESDAY_POSTS
from handlers.content.thursday import POSTS as THURSDAY_POSTS
from handlers.content.friday import POSTS as FRIDAY_POSTS
from handlers.content.saturday import POSTS as SATURDAY_POSTS
from handlers.content.sunday import POSTS as SUNDAY_POSTS


# ==========================
# SETTINGS
# ==========================

CHANNEL_USERNAME = "@TuneLiftMusic"

TIMEZONE = ZoneInfo("Africa/Lagos")

scheduler = AsyncIOScheduler(timezone=TIMEZONE)

# Change to False when you're done testing
TEST_MODE = False

def get_today_posts():
    today = datetime.now(TIMEZONE).strftime("%A")

    posts = {
        "Monday": MONDAY_POSTS,
        "Tuesday": TUESDAY_POSTS,
        "Wednesday": WEDNESDAY_POSTS,
        "Thursday": THURSDAY_POSTS,
        "Friday": FRIDAY_POSTS,
        "Saturday": SATURDAY_POSTS,
        "Sunday": SUNDAY_POSTS,
    }

    return today, posts[today]


async def auto_post(bot):
    day, posts = get_today_posts()

    post = random.choice(posts)

    await bot.send_message(
        chat_id=CHANNEL_USERNAME,
        text=post
    )

    print(f"✅ {day} post sent successfully.")


def start_scheduler(bot):

    scheduler.remove_all_jobs()

    if TEST_MODE:

        scheduler.add_job(
            auto_post,
            trigger="interval",
            minutes=1,
            args=[bot],
            id="test_post",
            replace_existing=True
        )

        print("🧪 TEST MODE ENABLED")
        print("⏰ Posting every 1 minute")

    else:

        scheduler.add_job(
            auto_post,
            trigger="cron",
            hour=9,
            minute=0,
            args=[bot],
            id="morning_post"
        )

        scheduler.add_job(
            auto_post,
            trigger="cron",
            hour=15,
            minute=0,
            args=[bot],
            id="afternoon_post"
        )

        scheduler.add_job(
            auto_post,
            trigger="cron",
            hour=20,
            minute=0,
            args=[bot],
            id="evening_post"
        )

        print("🚀 LIVE MODE ENABLED")
        print("🌍 Africa/Lagos Timezone")
        print("🕘 Posts: 09:00, 15:00, 20:00")

    scheduler.start()

    