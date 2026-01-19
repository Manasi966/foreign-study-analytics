# Foreign Study Cost & Affordability Analytics

## Overview
This project is a data-driven analytics system that evaluates and ranks foreign
study destinations based on affordability. It helps students identify cost-effective
countries and universities using quantitative decision models.

## Problem Statement
Students often struggle to compare foreign study options due to complex cost
structures involving tuition fees, living expenses, visa costs, income opportunities,
and scholarships.

## Solution
This system computes an affordability score using financial indicators and ranks:
- Countries by overall affordability
- Universities by tuition cost and global ranking

## Key Features
- Affordability score modeling
- Country ranking based on cost-benefit analysis
- University recommendation by country
- Budget-based filtering
- Interactive dashboard using Streamlit

## Technologies Used
- Python
- Pandas
- Streamlit
- Matplotlib

## Dataset
- 50 countries with tuition, living cost, visa cost, income, and scholarship probability
- 50 globally recognized universities with rankings and tuition fees
- Data generated programmatically for consistency and reproducibility

## How to Run
```bash
python create_csv.py
streamlit run app.py
