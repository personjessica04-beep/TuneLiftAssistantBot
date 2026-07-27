from database.database import initialize_database


def migrate():
    initialize_database()
    print("✅ Migration completed.")