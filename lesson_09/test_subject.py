import uuid

from sqlalchemy import text

from database import engine


def generate_subject_id():
    return int(uuid.uuid4().int % 1000000)


def create_subject(connection, subject_id, title):
    connection.execute(
        text(
            """
            INSERT INTO subject(subject_id, subject_title)
            VALUES (:id, :title)
            """
        ),
        {
            "id": subject_id,
            "title": title
        }
    )
    connection.commit()


def delete_subject(connection, subject_id):
    connection.execute(
        text(
            """
            DELETE FROM subject
            WHERE subject_id = :id
            """
        ),
        {
            "id": subject_id
        }
    )
    connection.commit()


def get_subject_title(connection, subject_id):
    result = connection.execute(
        text(
            """
            SELECT subject_title
            FROM subject
            WHERE subject_id = :id
            """
        ),
        {
            "id": subject_id
        }
    )

    row = result.fetchone()

    return row[0] if row else None


def test_create_subject():

    subject_id = generate_subject_id()

    with engine.connect() as connection:

        create_subject(
            connection,
            subject_id,
            "Philosophy"
        )

        title = get_subject_title(
            connection,
            subject_id
        )

        assert title == "Philosophy"

        delete_subject(
            connection,
            subject_id
        )


def test_update_subject():

    subject_id = generate_subject_id()

    with engine.connect() as connection:

        create_subject(
            connection,
            subject_id,
            "Old Subject"
        )

        connection.execute(
            text(
                """
                UPDATE subject
                SET subject_title = :title
                WHERE subject_id = :id
                """
            ),
            {
                "id": subject_id,
                "title": "New Subject"
            }
        )

        connection.commit()

        title = get_subject_title(
            connection,
            subject_id
        )

        assert title == "New Subject"

        delete_subject(
            connection,
            subject_id
        )


def test_delete_subject():

    subject_id = generate_subject_id()

    with engine.connect() as connection:

        create_subject(
            connection,
            subject_id,
            "Delete Subject"
        )

        delete_subject(
            connection,
            subject_id
        )

        title = get_subject_title(
            connection,
            subject_id
        )

        assert title is None
