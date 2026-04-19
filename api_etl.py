import requests
import pyodbc
import logging
from config import DB_CONFIG, API_URL

# ---------------- LOGGING ----------------
logging.basicConfig(
    filename="etl_log.txt",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("ETL job started")

# ---------------- EXTRACT ----------------
try:
    response = requests.get(API_URL)
    response.raise_for_status()
    data = response.json()
except Exception as e:
    logging.error(f"API Error: {e}")
    print("API Error:", e)
    exit()

if not data:
    logging.error("No data received from API")
    print("No data received")
    exit()

# ---------------- TRANSFORM ----------------
transformed_data = []

for user in data:
    try:
        name_parts = user['name'].split()
        first_name = name_parts[0]
        last_name = name_parts[-1]
        email = user['email']
        city = user['address']['city']

        # Validation
        if not first_name or not city or "@" not in email:
            print("Skipping bad record:", user)
            continue

        transformed_data.append(
            (user['id'], first_name, last_name, email, city)
        )

    except Exception as e:
        print("Error processing record:", e)
        continue

logging.info("Data transformed")

# ---------------- LOAD ----------------
try:
    conn = pyodbc.connect(
        f"DRIVER={{{DB_CONFIG['driver']}}};"
        f"SERVER={DB_CONFIG['server']};"
        f"DATABASE={DB_CONFIG['database']};"
        "Trusted_Connection=yes;"
    )

    cursor = conn.cursor()

    # UPSERT using MERGE (no duplicates)
    for row in transformed_data:
        cursor.execute("""
        MERGE users_api AS target
        USING (SELECT ? AS id, ? AS first_name, ? AS last_name, ? AS email, ? AS city) AS source
        ON target.id = source.id
        WHEN MATCHED THEN
            UPDATE SET 
                first_name = source.first_name,
                last_name = source.last_name,
                email = source.email,
                city = source.city
        WHEN NOT MATCHED THEN
            INSERT (id, first_name, last_name, email, city)
            VALUES (source.id, source.first_name, source.last_name, source.email, source.city);
        """, row)

    conn.commit()
    cursor.close()
    conn.close()

    logging.info("API data loaded successfully!")
    print("API data loaded successfully!")

except Exception as e:
    logging.error(f"DB Error: {e}")
    print("Database Error:", e)