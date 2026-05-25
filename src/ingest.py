import os
from pypdf import PdfReader
from chunker import chunk_text
from embedder import get_embedding
from config import DATABASE_URL

import psycopg2
from pgvector.psycopg2 import register_vector


# -----------------------
# Extract text safely
# -----------------------
def extract_text(pdf_path):
    reader = PdfReader(pdf_path)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:  # IMPORTANT FIX
            text += page_text

    return text


# -----------------------
# Store in database
# -----------------------
def store_chunks(chunks, source):

    conn = psycopg2.connect(DATABASE_URL, sslmode="require")
    register_vector(conn)
    cur = conn.cursor()

    for chunk in chunks:
        embedding = get_embedding(chunk)

        cur.execute(
            """
            INSERT INTO chunks (text, embedding, source)
            VALUES (%s, %s, %s)
            """,
            (chunk, embedding, source)
        )

    conn.commit()
    cur.close()
    conn.close()


# -----------------------
# MAIN PIPELINE
# -----------------------
if __name__ == "__main__":

    # FIX: safe path
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    DATA_PATH = os.path.join(BASE_DIR, "..", "data")

    DATA_PATH = os.path.abspath(DATA_PATH)

    # check folder exists
    if not os.path.exists(DATA_PATH):
        print("❌ data folder not found:", DATA_PATH)
        exit()

    print("Loading PDFs...")

    files_found = False

    for file in os.listdir(DATA_PATH):

        if file.endswith(".pdf"):
            files_found = True

            file_path = os.path.join(DATA_PATH, file)

            print(f"Processing: {file}")

            text = extract_text(file_path)

            if not text.strip():
                print(f"⚠️ No text found in {file}")
                continue

            chunks = chunk_text(text)

            print(f"Chunks created: {len(chunks)}")

            store_chunks(chunks, file)

    if not files_found:
        print("❌ No PDF files found in data folder")
    else:
        print("✅ Done. All documents stored in database.")