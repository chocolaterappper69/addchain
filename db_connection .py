import psycopg2
conn = psycopg2.connect(
    dbname="aidchain_db",
    user="postgres",
    password="aidchainpw",
    host="localhost",
    port="5432"
)
print("Connected successfully!")
conn.close()
