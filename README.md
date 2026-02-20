# 🌍 Global Temperature Trend Analysis  
### November 2023 – January 2024  
Python | SQL | Pandas | Matplotlib  

---

## 📌 Project Overview

This project analyzes global temperature trends between **November 2023 and January 2024** using real-world climate data sourced from Kaggle.

The objective was to build an end-to-end data analysis pipeline — from raw CSV data preprocessing to SQL-based aggregation and visualization of temperature trends.

---

## 🎯 Objectives

- Clean and preprocess raw climate dataset
- Filter data for specific time range (Nov 2023 – Jan 2024)
- Store processed data into SQLite database
- Perform SQL aggregation queries
- Visualize monthly temperature trends
- Identify seasonal temperature variation

---

## 🛠️ Tech Stack

- **Python**
- **Pandas**
- **SQLite**
- **Matplotlib**
- SQL (for aggregation queries)

---

## 📂 Project Structure


GlobalTemperatureTrend/
│

├── data/

│ └── GlobalLandTemperaturesByCountry.csv

│

├── src/

│ ├── preprocess.py

│ ├── database.py

│ ├── analysis.py

│ ├── visualize.py

│

├── main.py

├── requirements.txt

└── README.md


---

## ⚙️ How It Works

### 1️⃣ Data Preprocessing
- Converted date column into datetime format
- Removed missing values
- Filtered dataset for required time period

### 2️⃣ Database Integration
- Stored cleaned data into SQLite database
- Created structured table for analysis

### 3️⃣ SQL Analysis
- Calculated monthly average temperature
- Grouped data by month
- Identified temperature trends

### 4️⃣ Visualization
- Plotted temperature trend using Matplotlib
- Analyzed seasonal pattern between months

---

## 📊 Key Insights

- Temperature variation observed between November and January.
- Clear seasonal cooling pattern in most regions.
- Aggregated SQL queries helped identify monthly trend shifts.

---

## ▶️ How to Run

1. Clone the repository:


git clone <your-repo-link>


2. Install dependencies:


pip install -r requirements.txt


3. Run the project:


python main.py


---

## 📈 Future Enhancements

- Add anomaly detection
- Include country-wise comparison dashboard
- Deploy interactive dashboard using Streamlit
- Implement regression model for temperature prediction

---

## 💼 Resume Description

> Built an end-to-end climate data analysis pipeline using Python and SQL to analyze global temperature trends (Nov 2023 – Jan 2024), including data preprocessing, database integration, SQL aggregation, and visualization.

---

## 👨‍💻 Author

**Tushar**  
B.Tech Student | Data Analytics Enthusiast  
