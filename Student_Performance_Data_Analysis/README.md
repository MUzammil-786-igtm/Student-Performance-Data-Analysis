# Student Performance Data Analysis

## Project Overview

This project analyses student academic performance using Python. It explores students' marks in Mathematics, Science, and English, along with their attendance, daily study hours, and city.

The purpose is to practise a complete data-analysis workflow: loading data, exploring and cleaning it, calculating statistics, visualising patterns, and communicating findings.

## Project Objectives

- Load and inspect a student-performance dataset using Pandas.
- Check for missing values, duplicate records, data types, and invalid values.
- Calculate each student's average score and summarise academic performance.
- Compare average performance across cities.
- Examine relationships between study hours, attendance, and average score.
- Create charts using Matplotlib and Seaborn.
- Present findings in a clear project report.

## Dataset

The dataset is expected to contain these columns:

| Column | Description |
|---|---|
| `Name` | Student name |
| `Age` | Student age |
| `City` | Student's city |
| `Mathematics` | Mathematics marks |
| `Science` | Science marks |
| `English` | English marks |
| `Attendance` | Attendance percentage |
| `Study Hours` | Daily study hours |

Place the CSV file in the `dataset/` folder. The notebook should load the file using the correct relative path for your folder structure.

## Tools and Libraries

- Python
- Pandas
- Matplotlib
- Seaborn
- Jupyter Notebook

## Project Structure

A suggested folder structure is:

```text
Student_Performance_Data_Analysis/
├── dataset/
│   └── student_performance.csv
├── notebooks/
│   └── student_performance_completed.ipynb
├── visualizations/
│   └── (exported charts)
├── reports/
│   └── (final project report)
├── README.md
└── requirements.txt
```

If your actual filenames differ, update the paths and names in this README to match your repository.

## How to Run the Project

1. Install Python 3.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. (Recommended) Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   Windows PowerShell:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   macOS/Linux:

   ```bash
   source .venv/bin/activate
   ```

5. Install the required libraries:

   ```bash
   pip install -r requirements.txt
   ```

6. Open Jupyter Notebook:

   ```bash
   jupyter notebook
   ```

7. Open `notebooks/student_performance_completed.ipynb` and run the cells from top to bottom. Confirm that the CSV path in the notebook matches the location of your dataset.

## Analysis Performed

The notebook includes:

- Dataset inspection using `head()`, `tail()`, `shape`, `columns`, `dtypes`, `info()`, and `describe()`.
- Missing-value and duplicate checks.
- Data-type and value-range checks.
- Duplicate removal to create a cleaned DataFrame.
- Student average-score calculations and ranking.
- City-wise average-score comparison.
- Identification of students with an average score below the selected project threshold of 60.
- Descriptive statistics: mean, median, mode, standard deviation, minimum, and maximum.
- Correlation analysis for study hours, attendance, and average score.
- Visualisations including scatter plots, a box plot, a count plot, and a correlation heatmap, along with the other charts included in the notebook.

## Key Findings

The following findings are based on the outputs shared during the project. They should be checked against the final notebook and dataset before submission.

### Top five students by average score

| Student | Average score |
|---|---:|
| Yash | 96.00 |
| Aditi | 94.33 |
| Ananya | 94.00 |
| Zara | 92.67 |
| Priya | 91.67 |

### City-wise average score

| City | Average score |
|---|---:|
| Nagpur | 83.00 |
| Mumbai | 80.88 |
| Pune | 73.96 |
| Nashik | 68.43 |

Nagpur had the highest city-wise average score in the analysed dataset.

### Students below the selected support threshold

The project used an average score below 60 as a simple screening threshold:

| Student | Average score |
|---|---:|
| Aditya | 57.67 |
| Rohan | 49.00 |
| Karan | 44.33 |
| Om | 52.67 |

This threshold is used for this project analysis and is not a universal definition of academic performance.

### Descriptive statistics for Average Score

| Measure | Result |
|---|---:|
| Mean | 76.62 |
| Median | 80.33 |
| Mode | 81.67 and 88.00 |
| Standard deviation (sample) | 14.42 |
| Minimum | 44.33 |
| Maximum | 96.00 |

### Correlation results

| Variables | Correlation |
|---|---:|
| Study Hours and Average Score | 0.948 |
| Attendance and Average Score | 0.995 |
| Study Hours and Attendance | 0.933 |

The correlations are positive in this dataset. Correlation indicates an association and does not establish that one variable causes another. The dataset is relatively small, so the results should be interpreted cautiously. The very high correlations should also be checked for relationships created by how the dataset or calculated columns were constructed.

## Conclusion

This project demonstrates a practical Python data-analysis workflow for exploring student performance. It uses descriptive statistics and visualisations to compare academic results and investigate associations with attendance and study hours. The notebook and report should be treated as the primary evidence for all final conclusions.

## Author

Add your name, internship/training details, and submission date here before publishing the repository.
