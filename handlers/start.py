from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from aiogram import Bot

from keyboards.menu import join_channel_keyboard, main_menu
from aiogram.utils.keyboard import InlineKeyboardBuilder

router = Router()

CHANNEL_USERNAME = "@TuneLiftMusic"


async def is_member(bot: Bot, user_id: int):
    try:
        member = await bot.get_chat_member(CHANNEL_USERNAME, user_id)
        return member.status in ["member", "administrator", "creator"]
    except Exception:
        return False


def continue_keyboard():
    builder = InlineKeyboardBuilder()
    builder.button(text="🚀 Continue", callback_data="continue")
    return builder.as_markup()


@router.message(CommandStart())
async def start_command(message: Message, bot: Bot):

    if not await is_member(bot, message.from_user.id):
        await message.answer(
            "👋 Welcome to TuneLift Music!\n\n"
            "Before using this bot, please join our Telegram channel.",
            reply_markup=join_channel_keyboard()
        )
        return

    await message.answer(
        "🎵 *Welcome to TuneLift Music*\n\n"
        "From Great Music to Greater Reach.\n\n"
        "We help independent artists grow through ethical music promotion.\n\n"
        "👇 Press *Continue* to enter.",
        parse_mode="Markdown",
        reply_markup=continue_keyboard()
    )


@router.callback_query(F.data == "continue")
async def continue_bot(callback: CallbackQuery):
    await callback.message.edit_text(
        "🎉 Welcome to TuneLift Music!\n\n"
        "Choose an option below:",
        reply_markup=main_menu()
    )


@router.callback_query(F.data == "check_join")
async def check_join(callback: CallbackQuery, bot: Bot):

    if await is_member(bot, callback.from_user.id):
        await callback.message.edit_text(
            "🎵 *Welcome to TuneLift Music*\n\n"
            "From Great Music to Greater Reach.\n\n"
            "👇 Press *Continue* to enter.",
            parse_mode="Markdown",
            reply_markup=continue_keyboard()
        )
    else:
        await callback.answer(
            "❌ Please join the channel first.",
            show_alert=True
        )