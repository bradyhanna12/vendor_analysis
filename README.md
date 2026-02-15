Vendor Scoring Analysis Pipeline
A Python-based data analysis tool designed to ingest raw vendor RFP (Request for Proposal) responses, clean and normalize the data, and generate actionable visualizations for stakeholder decision-making.

This project automates the scoring process, transforming messy spreadsheet data into clear rankings, heatmaps, and distribution metrics.

Confidentiality Notice
The raw data (cleaned_vendor_data.csv) used in this analysis contains proprietary vendor information and internal scoring metrics.

To protect commercial confidentiality and adhere to non-disclosure agreements:

The dataset is NOT included in this repository.

The code is provided for demonstration purposes of the ETL and visualization logic.

To run this script, you must provide your own CSV file following the structure outlined in the "Data Structure" section below.

Features
This script performs a full ETL (Extract, Transform, Load) process:

Data Cleaning:

Removes metadata rows, #REF! errors, and summary lines.

Renames long, complex survey questions into standardized IDs (Q1, Q2, etc.).

Converts mixed data types into numeric scores for analysis.

Visualization:

Leaderboard: A ranked bar chart of the top 15 vendors.

Strengths & Weaknesses: A heatmap showing score breakdowns per question for the top 10 vendors.

Fairness Check: A boxplot analyzing the score distribution for each question to identify "too easy" or "too hard" criteria.

Distribution: A histogram of total scores to identify vendor tiers.

Prerequisites
This project requires Python 3.8+ and the following libraries:

pandas (Data manipulation)

matplotlib (Plotting engine)

seaborn (Statistical data visualization)

Installation & Usage
Clone the repository:

Bash
git clone https://github.com/yourusername/vendor-analysis.git
cd vendor-analysis
Install dependencies:

Bash
pip install -r requirements.txt
Add your Data:
Place your raw CSV file in the data/ directory.

Note: Ensure the file path in main.py matches your file name.

Run the analysis:

Bash
python visualizations.py
View Results:
Check the figures/ directory for the generated PNG reports.

Project Structure
.
├── visualizations.py     # Main script (ETL & Visualization logic)
├── .gitignore            # Ensures data/ and figures/ are not uploaded
├── README.md             # Project documentation
├── requirements.txt      # Library dependencies
├── data/                 # [IGNORED] Stores confidential CSV input
└── figures/              # [IGNORED] Stores generated visualization images
📝 Data Structure
The script expects a CSV input with the following general layout:

Header Row: Located after initial instruction rows (script skips first 10 rows by default).

Data Structure
The script expects a CSV input with the following general layout:
Header Row: Located after initial instruction rows (script skips first 10 rows by default).
Column 1: VENDOR (Name of the company).
Column 2: GENERAL QUESTIONS TOTAL SCORE (Numeric).
Columns 5-33: Survey Questions (Strings or Integers).