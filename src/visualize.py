import matplotlib.pyplot as plt

def plot_trend(df):
    plt.figure()
    plt.plot(df['month'], df['avg_temperature'])
    plt.xlabel("Month")
    plt.ylabel("Average Temperature")
    plt.title("Global Temperature Trend (Nov 2023 - Jan 2024)")
    plt.show()