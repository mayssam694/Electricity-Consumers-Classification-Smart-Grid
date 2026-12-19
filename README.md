# 📊 Electricity Consumers Classification – Smart Grid

## 📌 Overview
In a smart grid, understanding **who consumes electricity and how** helps utilities balance load, detect anomalies and design better tariffs.
This project analyses electricity consumption data and uses **machine learning** to classify consumers by their usage profile, then shows everything in an **interactive Streamlit dashboard**.

## ✨ Features
- 🔍 Exploratory data analysis of consumption patterns (notebook)
- 🤖 ML classification of electricity consumers (scikit-learn)
- 📈 Interactive dashboard to explore the data and the results (Streamlit)

## 🛠️ Tech stack
Python · pandas · NumPy · scikit-learn · Matplotlib · Seaborn · Jupyter · Streamlit

## 📁 Project structure
```
├── Electric_consumption.ipynb   # data analysis + models
├── dashboard.py                 # Streamlit dashboard
├── dataset/                     # data (large files not versioned)
└── References/                  # papers and documentation
```

## ▶️ How to run
```bash
git clone https://github.com/mayssam694/Electricity-Consumers-Classification-Smart-Grid.git
cd Electricity-Consumers-Classification-Smart-Grid
pip install pandas numpy scikit-learn matplotlib seaborn jupyter streamlit

# 1. Analysis notebook
jupyter notebook Electric_consumption.ipynb

# 2. Dashboard → http://localhost:8501
streamlit run dashboard.py
```
> ⚠️ Data file paths are currently absolute Windows paths. Update them in the notebook and in `dashboard.py` to point to your local `dataset/` folder.

## 📸 Dashboard
<!-- Add a screenshot: ![Dashboard](images/dashboard.png) -->
_Screenshot coming soon._

## 👩‍💻 Author
**Mayssam Mabrouki** – ICT Engineer, SUP'COM · [LinkedIn](https://www.linkedin.com/in/mayssam-mabrouki)
