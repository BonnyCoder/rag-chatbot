import psycopg2

DB_URL = "postgresql://postgres.piwykmxefkpuywzfwiuq:vum&.dfds.wyZ9Z@aws-1-eu-north-1.pooler.supabase.com:6543/postgres"

conn = psycopg2.connect(DB_URL)

print("Connected successfully!")

conn.close()