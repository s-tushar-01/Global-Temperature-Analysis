import sqlite3

def store_to_db(df, db_name="temperature.db"):
    conn = sqlite3.connect(db_name)
    df.to_sql("temperature_data", conn, if_exists="replace", index=False)
    conn.close()
    print("Data stored in database successfully.")