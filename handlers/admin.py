from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from config import ADMIN_ID
from keyboards.admin import admin_menu

router = Router()


@router.message(Command("admin"))
async def admin_panel(message: Message):

    if message.from_user.id != ADMIN_ID:
        await message.answer("❌ Access Denied.")
        return

    await message.answer(
        "🎵 <b>TuneLift Admin Dashboard</b>\n\n"
        "Welcome back, Admin.\n\n"
        "Choose an option below.",
        parse_mode="HTML",
        reply_markup=admin_menu()
    )
    