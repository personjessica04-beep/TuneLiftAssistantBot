from aiogram.utils.keyboard import InlineKeyboardBuilder


def join_channel_keyboard():
    builder = InlineKeyboardBuilder()

    builder.button(
        text="📢 Join Channel",
        url="https://t.me/TuneLiftMusic"
    )

    builder.button(
        text="✅ I've Joined",
        callback_data="check_join"
    )

    builder.adjust(1)

    return builder.as_markup()


def main_menu():
    builder = InlineKeyboardBuilder()

    builder.button(
        text="🎵 Submit Music",
        callback_data="submit_music"
    )

    builder.button(
        text="💼 Services",
        callback_data="services"
    )

    builder.button(
        text="📞 Support",
        callback_data="support"
    )

    builder.adjust(1)

    return builder.as_markup()