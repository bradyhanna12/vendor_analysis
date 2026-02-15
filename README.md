# Vendor RFP Analysis & Visualization Pipeline

A Python-based ETL (Extract, Transform, Load) tool designed to analyze Request for Proposal (RFP) responses. This script ingests raw vendor scoring data, cleans proprietary metadata, and generates actionable visualizations to aid in stakeholder decision-making.

---

## 🔒 Confidentiality Notice

**IMPORTANT:** The raw dataset used in this analysis (`cleaned_vendor_data.csv`) contains **proprietary vendor information and internal scoring metrics**.

To protect commercial confidentiality:
1.  **The dataset is NOT included in this repository.** It is listed in `.gitignore` to prevent accidental upload.
2.  The code is provided for demonstration purposes of the data cleaning and visualization logic.
3.  To run this locally, you must provide your own dataset following the schema outlined in "Data Structure" below.

---

## 📊 Key Features

* **Automated Data Cleaning:**
    * Removes administrative rows, `#REF!` errors, and summary lines.
    * Standardizes column names (maps long survey questions to `Q1`, `Q2`, etc.).
    * Converts mixed data types to numeric scores.
* **Visualizations:**
    * **Leaderboard:** Ranked bar chart of the top 15 vendors.
    * **Heatmap:** Detailed breakdown of scores per question for the top 10 vendors.
    * **Fairness Analysis:** Boxplot showing the distribution of scores for each question (identifying "easy" vs. "hard" criteria).
    * **Distribution:** Histogram of total scores to identify vendor tiers.

---

## 🛠️ Tech Stack

* **Python 3.8+**
* **Pandas:** Data manipulation and cleaning.
* **Seaborn & Matplotlib:** Statistical data visualization.

---

## 🚀 Setup & Usage

### 1. Clone the Repository
    git clone https://github.com/YOUR_USERNAME/vendor-analysis.git
    cd vendor-analysis

### 2. Install Dependencies
    pip install -r requirements.txt

### 3. Add Data
Place your raw CSV file in the `data/` directory.
*Note: The script expects a file named `cleaned_vendor_data.csv` by default.*

### 4. Run the Analysis
    python visualizations.py

### 5. View Results
All generated charts are saved automatically to the `figures/` directory.

---

## 📂 Project Structure

    vendor-analysis/
    ├── visualizations.py    # Main script (ETL & Visualization logic)
    ├── requirements.txt      # Project dependencies
    ├── .gitignore            # Security rules (hides data & figures)
    ├── README.md             # Project documentation
    ├── data/                 # [Local Only] Stores confidential CSV input
    └── figures/              # [Local Only] Stores generated PNG reports

## 📝 Input Data Schema

The script expects a CSV file with the following structure:

| Column | Description |
| :--- | :--- |
| **VENDOR** | Name of the company |
| **GENERAL QUESTIONS TOTAL SCORE** | Numeric total score |
| **Column 5 - 33** | Individual Question Scores (Q1 - Q29) |

---

## 📜 License

This project is for portfolio demonstration purposes. All rights to the underlying data methodology belong to the original organization.