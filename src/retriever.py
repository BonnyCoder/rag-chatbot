import psycopg2
from pgvector import Vector
from pgvector.psycopg2 import register_vector
from config import DATABASE_URL, TOP_K

def retrieve_chunks(question_embedding):

    conn = psycopg2.connect(DATABASE_URL)
    register_vector(conn)

    question_embedding = Vector(question_embedding)

    cur = conn.cursor()

    cur.execute(
        """
        SELECT text
        FROM chunks
        ORDER BY embedding <=> %s
        LIMIT %s
        """,
        (question_embedding, TOP_K)
    )

    results = cur.fetchall()

    cur.close()
    conn.close()

    return [row[0] for row in results]