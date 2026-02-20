import sqlite3
import pandas as pd

def monthly_average(db_name="temperature.db"):
    conn = sqlite3.connect(db_name)
    
    query = """
    SELECT 
        strftime('%m', date) as month,
        AVG(avg_temp) as avg_temperature
    FROM temperature_data
    GROUP BY month
    ORDER BY month;
    """
    
    result = pd.read_sql_query(query, conn)
    conn.close()
    
    return result