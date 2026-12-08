import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Define paths
base_path = r'C:\Users\Admin\OneDrive\Dataset\Desktop\Student_Performance_Data_Analysis'
data_path = os.path.join(base_path, 'dataset', 'student_performance.csv')
viz_path = os.path.join(base_path, 'visualizations')

# Create visualizations folder if it doesn't exist
if not os.path.exists(viz_path):
    os.makedirs(viz_path)

# Load data (replace with actual loading logic if needed)
try:
    df = pd.read_csv(data_path)
    print("Data loaded successfully.")

    # Example Visualizations (replace with actual analysis)
    # 1. Bar Chart
    plt.figure()
    df.iloc[:, 0].value_counts().plot(kind='bar') # Example column
    plt.title('Bar Chart Example')
    plt.savefig(os.path.join(viz_path, 'bar_chart.png'))
    plt.close()

    # 2. Histogram
    plt.figure()
    df.iloc[:, 1].hist(bins=10) # Example column
    plt.title('Histogram Example')
    plt.savefig(os.path.join(viz_path, 'histogram_10_bins.png'))
    plt.close()

    # 3. Scatter Plot
    plt.figure()
    plt.scatter(df.iloc[:, 0], df.iloc[:, 1]) # Example columns
    plt.title('Scatter Plot Example')
    plt.savefig(os.path.join(viz_path, 'scatter_plot.png'))
    plt.close()

    print("Example visualizations generated.")

except FileNotFoundError:
    print(f"Error: Data file not found at {data_path}")
except Exception as e:
    print(f"An error occurred: {e}")
