# Movie-Recommendation-System

# 🎬 Indian Film Recommendation Dashboard

An end-to-end data processing and interactive deployment pipeline built to sanitize, analyze, and surface optimized movie suggestions from a database of Indian cinema. This project transitions raw, noisy datasets into a streamlined web utility using **Python**, **Pandas**, and **Streamlit**.

## 🚀 Live Demo
*(If you host your dashboard app online using Streamlit Community Cloud, paste the link here!)*

## 🧩 Architectural Decisions & Data Engineering Story

### 1. Robust Data Cleansing & Integrity Guardrails
Real-world datasets are incredibly messy. During the initial profiling phase inside Jupyter, several key data engineering hurdles were isolated and structurally resolved:
* **The "Hidden Drop" Strategy:** Dropped unhelpful tracking artifacts like `ID` and `Timing(min)` to prevent feature redundancy.
* **Implicit Missing Values:** The categorical `Genre` column masked missing labels as character dashes (`-`). These strings were programmatically tracked, scrubbed via regular expressions (`regex=True`), and neutralized using Pandas null-handling mechanics.
* **Imputation Protocols:** Handled missing numerical features by dynamically converting columns to uniform numeric distributions via `pd.to_numeric()`, casting errors to `NaN`, and cleanly imputing blank values using column **medians** to shield the data from outlier distortions (`Year`, `Rating(10)`, and `Votes`).
* **Feature Skew Neutralization:** Extracted frequencies of all individual categories and collapsed extreme low-frequency tail metrics (genres appearing fewer than 50 times total) into an aggregative `'Other'` bucket to streamline distribution plots.

### 2. Strategic Machine Learning Pivot
The initial development phase explored building multi-class text classifiers (utilizing vectorization and classification models like Logistic Regression and Naive Bayes) to predict missing genres based strictly on the text inside the `'Movie Name'` column. 

However, because movie titles are extremely brief, text pattern learning bounded out at low accuracy thresholds. Recognizing that applying a model with low precision would introduce mathematical noise and break analytical reliability, **the machine learning approach was intentionally pivoted to an exact query filtration matrix**—demonstrating a business-first focus on data safety over using ML as a buzzword.

### 3. Bulletproof Production App Architecture
To move the analytics stack out of localized notebooks and into user hands, a fully responsive user-interface dashboard was built with a custom **Dynamic Column Auto-Detector**. By engineering a normalization keyword mapping function (`find_column`), the system safely parses string types on data load regardless of spelling or casing mismatches (`Rating(10)`, `Movie Name`, `Genre`).

---

## 📁 Project Repository Structure
* `app.py`: Production file housing the Streamlit engine, user slider framework, and the column-matching pipeline.
* `cleaned_analysis_data.csv`: Cleaned data spreadsheet asset generated at the end of the preprocessing loop.
* `data_preprocessing.ipynb`: Core notebook documenting column stripping, statistical profiling distributions, and seaborn bar chart generation.
* `requirements.txt`: Project infrastructure definitions mapping out system libraries.

---

## 💻 Technical Stack
* **Languages:** Python
* **Data Processing:** Pandas, NumPy
* **Prototyping & Analysis:** Jupyter Notebook, Scikit-learn
* **Data Visualization:** Seaborn, Matplotlib
* **Web App Core Engine:** Streamlit
* **Styling Framework:** Custom CSS / HTML DOM injection

---

## 🛠️ Local Environment Installation

To run this dashboard application on your local machine, execute these steps in sequence:

1. **Clone the project repository folder:**
   ```bash
   git clone https://github.com
   cd YOUR_REPOSITORY_NAME
   ```

2. **Install dependency libraries specified in the environment file:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Launch the internal Streamlit web server engine instance:**
   ```bash
   streamlit run app.py
   ```
