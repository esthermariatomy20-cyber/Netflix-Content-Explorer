# 🎬 Netflix Content Explorer

A Python-based Exploratory Data Analysis (EDA) project that explores Netflix movies and TV shows to discover insights about content distribution, release trends, countries, genres and ratings.

## 📌 Project Overview

This project analyzes the Netflix Movies and TV Shows dataset using Python and data analysis libraries.

It focuses on understanding Netflix's content library through data cleaning, statistical analysis, filtering and visualization.

## 🎯 Objectives

- Explore the Netflix dataset.
- Analyze Movies and TV Shows distribution.
- Identify content addition trends over the years.
- Explore country-wise content distribution.
- Identify popular genres and ratings.
- Extract meaningful insights from the dataset.

## 📂 Dataset

- **Dataset:** Netflix Movies and TV Shows
- **Original records:** 8,807
- **Cleaned records:** 8,797
- **Columns:** 12 original columns, with an additional year_added column after cleaning.

The dataset is available on Kaggle. Search for *Netflix Movies and TV Shows*.

Place the downloaded CSV file in the `01_Dataset` folder.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Jupyter Notebook

## ⚙️ Project Workflow

### 1. Data Loading
- Imported the Netflix dataset.
- Examined rows, columns and data types.
- Explored the dataset structure.

### 2. Data Cleaning
- Handled missing values.
- Removed duplicate records.
- Created an additional `year_added` column.

### 3. Exploratory Data Analysis
- Movies vs TV Shows distribution.
- Content added per year.
- Country-wise content analysis.
- Genre distribution.
- Rating distribution.
- Release year analysis.

### 4. Interactive Exploration
- Searched for titles using keywords.
- Explored movie and TV show information.

## 📊 Key Findings

| Analysis | Result |
|---|---:|
| Cleaned records | 8,797 |
| Movies | 6,131 |
| TV Shows | 2,666 |
| Top content country | United States |
| Top genre | International Movies |
| Most common rating | TV-MA |
| Peak content addition year | 2019 |

### Additional Insights

- The United States contributed the largest number of titles.
- India was among the major content-producing countries.
- Content additions peaked in 2019.
- Movies represented the majority of the Netflix catalogue.

## 📁 Project Structure

```text
Netflix-Content-Explorer/
│
├── 01_Dataset/
│   └── netflix_titles.csv
│
├── 02_Analysis/
│   ├── netflix_analysis.ipynb
│   └── explorer.py
│
├── 03_Output/
│   └── insights.txt
│
├── 04_Documentation/
│   └── README.md
│
└── README.md
```

## 🚀 How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Install the required libraries

```bash
python -m pip install pandas numpy matplotlib
```

### 3. Add the dataset

Place the downloaded Netflix CSV file inside the `01_Dataset` folder.

### 4. Run the Jupyter Notebook

```bash
jupyter notebook
```

Open `netflix_analysis.ipynb` and execute the cells.

## 🔮 Future Improvements

- Build an interactive Netflix dashboard.
- Add more advanced visualizations.
- Explore content trends over time.
- Develop a recommendation system.
- Create an interactive web-based content explorer.

## 👩‍💻 Author

**Esthermaria Tomy**

First-Year Computer Science Engineering Student  
Specialization: Artificial Intelligence

Interested in Artificial Intelligence, Machine Learning, Cybersecurity and innovative technology.

---

⭐ If you find this project interesting, feel free to explore the repository!
