from aiogram import Router, F
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.context import FSMContext

from states.submit import SubmitMusic
from config import ADMIN_ID
from database.queries import add_submission

router = Router()


@router.callback_query(F.data == "submit_music")
async def submit_music(callback: CallbackQuery, state: FSMContext):
    await state.set_state(SubmitMusic.artist_name)

    await callback.message.edit_text(
        "🎤 Let's submit your music!\n\n"
        "👤 What is your Artist Name?"
    )


@router.message(SubmitMusic.artist_name)
async def artist_name(message: Message, state: FSMContext):
    await state.update_data(artist_name=message.text)
    await state.set_state(SubmitMusic.song_title)

    await message.answer(
        "🎵 Great!\n\nNow send your Song Title."
    )


@router.message(SubmitMusic.song_title)
async def song_title(message: Message, state: FSMContext):
    await state.update_data(song_title=message.text)
    await state.set_state(SubmitMusic.spotify_link)

    await message.answer(
        "🔗 Now send your Spotify Link."
    )


@router.message(SubmitMusic.spotify_link)
async def spotify_link(message: Message, state: FSMContext):
    await state.update_data(spotify_link=message.text)
    await state.set_state(SubmitMusic.genre)

    await message.answer(
        "🎼 What genre is your music?\n\n"
        "Example: Afrobeats, Hip-Hop, Gospel, Pop..."
    )


@router.message(SubmitMusic.genre)
async def genre(message: Message, state: FSMContext):
    await state.update_data(genre=message.text)
    await state.set_state(SubmitMusic.country)

    await message.answer(
        "🌍 Which country are you from?"
    )


@router.message(SubmitMusic.country)
async def country(message: Message, state: FSMContext):
    await state.update_data(country=message.text)
    await state.set_state(SubmitMusic.email)

    await message.answer(
        "📧 What's your email address?"
    )


@router.message(SubmitMusic.email)
async def email(message: Message, state: FSMContext):
    await state.update_data(email=message.text)
    await state.set_state(SubmitMusic.promotion_goal)

    await message.answer(
        "🎯 What is your promotion goal?\n\n"
        "Example: More streams, playlist placements, monthly listeners..."
    )


@router.message(SubmitMusic.promotion_goal)
async def promotion_goal(message: Message, state: FSMContext):
    await state.update_data(promotion_goal=message.text)

    data = await state.get_data()

    # Save submission to SQLite database
    add_submission(
        artist_name=data["artist_name"],
        song_title=data["song_title"],
        spotify_link=data["spotify_link"],
        genre=data["genre"],
        country=data["country"],
        email=data["email"],
        promotion_goal=data["promotion_goal"],
    )

    # Send notification to admin
    await message.bot.send_message(
        chat_id=ADMIN_ID,
        text=(
            "🎵 <b>NEW MUSIC SUBMISSION</b>\n\n"
            f"👤 <b>Artist:</b> {data['artist_name']}\n"
            f"🎵 <b>Song:</b> {data['song_title']}\n"
            f"🔗 <b>Spotify:</b> {data['spotify_link']}\n"
            f"🎼 <b>Genre:</b> {data['genre']}\n"
            f"🌍 <b>Country:</b> {data['country']}\n"
            f"📧 <b>Email:</b> {data['email']}\n"
            f"🎯 <b>Promotion Goal:</b> {data['promotion_goal']}"
        ),
        parse_mode="HTML"
    )

    # Thank the user
    await message.answer(
        "✅ <b>Your music has been submitted successfully!</b>\n\n"
        f"👤 Artist: {data['artist_name']}\n"
        f"🎵 Song: {data['song_title']}\n"
        f"🎼 Genre: {data['genre']}\n"
        f"🌍 Country: {data['country']}\n\n"
        "🚀 Thank you for choosing TuneLift Music.\n"
        "Our team will review your submission and contact you if needed.",
        parse_mode="HTML"
    )

    await state.clear()