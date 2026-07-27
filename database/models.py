class Submission:

    def __init__(
        self,
        artist_name,
        song_title,
        spotify_link,
        genre,
        country,
        email,
        promotion_goal,
        status="Pending"
    ):
        self.artist_name = artist_name
        self.song_title = song_title
        self.spotify_link = spotify_link
        self.genre = genre
        self.country = country
        self.email = email
        self.promotion_goal = promotion_goal
        self.status = status