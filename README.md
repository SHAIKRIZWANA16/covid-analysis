COVID-19 Data Analysis Project

A simple end-to-end data analysis project using Python.
This project demonstrates how to load, clean, analyze, and visualize COVID-19 case trends using Pandas and Matplotlib.

Project Overview

This project focuses on analyzing daily COVID-19 data such as:

*Confirmed cases
*Deaths
*Recoveries

The aim is to identify patterns, observe trends, and visualize the progression of the pandemic over time.

---

Objectives

* Learn how to handle real-world datasets
* Perform data cleaning and preprocessing
* Conduct exploratory data analysis (EDA)
* Visualize results using charts
* Understand trends in COVID-19 spread

---

📁 Dataset

The dataset contains the following columns:

| Column    | Description           |
| --------- | --------------------- |
| date      | Date of report        |
| confirmed | Total confirmed cases |
| deaths    | Total deaths          |
| recovered | Total recovered cases |

Ensure the CSV file is saved as:

```
owid-covid-data.csv
```

---

 🛠️Tech Stack

Python 3
VS Code
Pandas
Matplotlib

---

🚀How to Run the Project

1. Clone the Repository**

```bash
git clone https://github.com/yourusername/covid-data-analysis.git
cd covid-data-analysis
```

2. Install Dependencies

```bash
pip3 install pandas matplotlib
```

3. Place the Dataset

Ensure `owid-covid-data.csv` is inside the project folder.

4. Run the Script

```bash
python3 covid_analysis.py
```

---

📊Features

* Loads and cleans dataset
* Converts dates into readable format
* Generates line graphs for:

  * Confirmed cases
  * Deaths
  * Recoveries
* Bar charts for daily rises
* Displays key observations

---

 📈Sample Visualizations

* Line chart of confirmed cases
* Death vs Recovery comparison
* Daily trend bars

(*Your code will generate these when executed.*)

---

🧠 Key Insights
* Confirmed cases show a consistent upward trend
* Deaths increase with a lag after confirmed cases rise
* Recovery rates improve with time
* Wave-like peaks clearly visible

---

📚 project Structure

```
├── covid_analysis.py      # Main Python analysis script
├── covid_data.csv         # Dataset file
├── README.md              # Project documentation
└── outputs/               # Generated charts (optional)
```

---

🔮Future Enhancements

* Add forecasting models (ARIMA, LSTM)
* Build a dashboard using Streamlit or Power BI
* Use real-time COVID-19 API datasets
* Add a comparison by region/country

--
