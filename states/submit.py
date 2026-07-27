from aiogram.fsm.state import State, StatesGroup


class SubmitMusic(StatesGroup):
    artist_name = State()
    song_title = State()
    spotify_link = State()
    genre = State()
    country = State()
    email = State()
    promotion_goal = State()