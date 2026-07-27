from database.database import get_connection


def add_submission(
    artist_name,
    song_title,
    spotify_link,
    genre,
    country,
    email,
    promotion_goal,
):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO submissions(
            artist_name,
            song_title,
            spotify_link,
            genre,
            country,
            email,
            promotion_goal
        )
        VALUES(?,?,?,?,?,?,?)
        """,
        (
            artist_name,
            song_title,
            spotify_link,
            genre,
            country,
            email,
            promotion_goal,
        ),
    )

    conn.commit()
    conn.close()


def get_all_submissions():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM submissions ORDER BY created_at DESC"
    )

    rows = cursor.fetchall()

    conn.close()

    return rows


def get_pending_submissions():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM submissions WHERE status='Pending'"
    )

    rows = cursor.fetchall()

    conn.close()

    return rows


def update_status(submission_id, status):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE submissions
        SET status=?
        WHERE id=?
        """,
        (status, submission_id),
    )

    conn.commit()
    conn.close()