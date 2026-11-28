[![Sales Analysis CI](https://github.com/aruthra03v30/Sales_Performance_Analysis/actions/workflows/python-ci.yml/badge.svg)](https://github.com/aruthra03v30/Sales_Performance_Analysis/actions/workflows/python-ci.yml)

# Sales Performance Analysis 📊

A Python-based exploratory data analysis project using the Superstore Sales dataset to understand sales performance across regions, product categories, and time periods.

## 🎯 Project Objectives
- Evaluate overall sales performance using key business KPIs.
- Compare revenue across regions and product categories.
- Identify the strongest sales month.
- Translate the analysis into practical business observations.

## 🧰 Tools & Technologies
- **Python** – analysis workflow
- **Pandas** – data manipulation
- **NumPy** – numerical operations
- **Matplotlib** – data visualization
- **Google Colab** – notebook environment

## 📌 Key Results
| Metric | Result |
|---|---:|
| Total Revenue | 2,261,536.78 |
| Total Orders | 4,922 |
| Total Customers | 793 |
| Average Order Value | 459.48 |
| Top Revenue Region | West |
| Top Revenue Category | Technology |
| Best Sales Month | November |

## 🔎 Analysis Workflow
1. Load and inspect the Superstore dataset.
2. Prepare and analyze the sales data using Python.
3. Calculate the business KPIs listed above.
4. Compare performance by region, category, and month.
5. Summarize the key findings for business decision-making.

## 💡 Key Takeaways
- The West region generated the highest revenue.
- Technology was the leading category by revenue.
- November was the strongest sales month in the analysis.

## ▶️ How to Explore
1. Open the analysis notebook in this repository.
2. Run it in Google Colab or a local Jupyter environment.
3. Ensure the dataset used by the notebook is available at the path specified in the notebook.

## 👩‍💻 Author
**Aruthra V S**  
[MCA Student | Aspiring Data Analyst](https://github.com/aruthra03v30)

---
If you find this project useful, feel free to explore the repository and share feedback.


## Run the Python analysis locally

A reproducible command-line version of the analysis is included alongside the original notebook. It runs with Python and a CSV file, creates a KPI summary, and exports charts.

### 1. Set up the environment

```bash
git clone https://github.com/aruthra03v30/Sales_Performance_Analysis.git
cd Sales_Performance_Analysis
python -m venv .venv
```

Activate the environment:

**Windows**
```bash
.venv\\Scripts\\activate
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

### 2. Run with the included sample data

```bash
python sales_analysis.py --input data/sample_sales.csv --output outputs
```

The command creates `outputs/summary.json` and chart images. The included sample CSV is **synthetic demonstration data**, not the original project dataset and not the source of the headline findings above.

### 3. Run with the full project dataset

Provide your own authorized CSV containing these columns:

`Order_ID`, `Order_Date`, `Customer_ID`, `Region`, `Category`, `Product_Name`, `State`, and `Sales`.

Then run:

```bash
python sales_analysis.py --input path/to/your_sales_data.csv --output outputs
```

The original notebook was created in Google Colab and expects an uploaded ZIP archive containing `superstore_final_dataset (1).csv`. That archive is not included in this repository, so obtain the dataset separately before running the original notebook. Do not upload datasets unless you have permission to share them.

### 4. Run tests

```bash
python -m unittest discover -s tests -v
```

GitHub Actions also runs the unit tests and sample analysis on pushes and pull requests. A passing CI check validates the sample-data workflow; it does not validate the separately supplied full dataset.

### Run the notebook from a fresh clone

The notebook now runs with the included **synthetic** sample dataset, so you can demonstrate the workflow without downloading the original data. For the full project analysis, supply the original ZIP archive described above. The sample output must not be presented as the original dataset's findings.


## 📸 Dashboard & Chart Gallery

The following charts are included in this repository and illustrate the original analysis outputs:

![Monthly revenue trend](monthly%20revenue%20trend.png)

![Revenue by category](revenue%20by%20category.png)

![Revenue by region](revenue%20by%20region.png)

![Top 10 products by sales](top%2010%20product%20by%20sales.png)

![Top 10 states by revenue](top10%20states%20by%20revenue.png)

![Bottom 10 products by sales](bottom%2010%20product%20by%20sales.png)
