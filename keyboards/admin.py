from aiogram.utils.keyboard import InlineKeyboardBuilder


def admin_menu():
    builder = InlineKeyboardBuilder()

    builder.button(
        text="📥 Music Submissions",
        callback_data="admin_submissions"
    )

    builder.button(
        text="👥 Users",
        callback_data="admin_users"
    )

    builder.button(
        text="📊 Statistics",
        callback_data="admin_stats"
    )

    builder.button(
        text="📢 Broadcast",
        callback_data="admin_broadcast"
    )

    builder.button(
        text="📝 Scheduler",
        callback_data="admin_scheduler"
    )

    builder.button(
        text="⚙️ Settings",
        callback_data="admin_settings"
    )

    builder.button(
        text="💾 Database Backup",
        callback_data="admin_backup"
    )

    builder.adjust(1)

    return builder.as_markup()


def back_to_admin():
    builder = InlineKeyboardBuilder()

    builder.button(
        text="⬅️ Back to Admin",
        callback_data="back_admin"
    )

    return builder.as_markup()


def submissions_keyboard():
    builder = InlineKeyboardBuilder()

    builder.button(
        text="🔄 Refresh",
        callback_data="admin_submissions"
    )

    builder.button(
        text="⬅️ Back",
        callback_data="back_admin"
    )

    builder.adjust(1)

    return builder.as_markup()