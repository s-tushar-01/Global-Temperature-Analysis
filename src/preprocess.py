import pandas as pd

def preprocess_data(file_path, start_date, end_date):
    df = pd.read_csv(file_path)

    # Rename columns
    df = df.rename(columns={
        "dt": "date",
        "AverageTemperature": "avg_temp"
    })

    # Convert to datetime
    df['date'] = pd.to_datetime(df['date'])

    # Filter date range
    df = df[(df['date'] >= start_date) &
            (df['date'] <= end_date)]

    # Remove missing values
    df = df.dropna()

    return df