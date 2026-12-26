Zippto Night Owl Business Analytics

🚀 Live Dashboard

Explore the deployed Zippto Night Owl Analytics Dashboard:

[Open Live Dashboard](https://manishgahane34-zippto-night-owl-analysis-app-nggqwl.streamlit.app/)

Project Overview

Zippto is a 10-minute grocery delivery platform. This project analyzes its Night Owl delivery service, operating between 12:00 AM and 4:00 AM, to understand business performance, customer behavior, operational efficiency, and profitability.

Objectives

- Analyze night and day order performance.
- Calculate GMV, AOV, and contribution margin.
- Compare performance across cities and hour bands.
- Identify data quality issues and clean the dataset.
- Evaluate the free-delivery experiment.
- Provide business recommendations based on the analysis.

Tools & Technologies

- Python
- Pandas
- Google Colab
- SQL
- Data Analysis and Visualization
- GitHub
- Streamlit

Key Findings

| Metric | Result |
|---|---:|
| Total delivered orders | 316,981 |
| Night order share | 16.89% |
| Night AOV | ₹475.08 |
| Day AOV | ₹575.30 |
| Night on-time delivery | 80.31% |
| Day on-time delivery | 66.58% |
| Night contribution margin/order | -₹24.36 |
| Day contribution margin/order | ₹94.88 |
| Night repeat rate | 85.72% |

City Performance

Bengaluru recorded the highest net GMV since launch, followed by Mumbai, Gurugram, and Hyderabad.

Hyderabad had the most negative night contribution margin per order.

Data Cleaning

The analysis included:
- Duplicate order removal.
- Timestamp standardization.
- City name standardization.
- Refund and test-order handling.
- Data quality auditing.

A total of 3,702 duplicate order rows were removed.

Repository Files

- `Zippto_Night_Owl_Analysis.ipynb` – Analysis notebook.
- `app.py` – Streamlit dashboard application.
- `requirements.txt` – Required Python libraries.
- `zippto_dashboard_data.csv` – Dashboard dataset.
- `data_quality_audit.csv` – Data quality report.
- `city_unit_economics.csv` – City-level economics.
- `hour_band_unit_economics.csv` – Hour-band economics.
- `store_night_cost_allocation.csv` – Store-night fixed-cost allocation.
- `weekly_experiment_trend.csv` – Weekly experiment trends.
- `experiment_readout.csv` – Experiment analysis output.
- `zippto_12_answers.csv` – Answers to the 12 business questions.

Conclusion

The analysis highlights that night operations have strong repeat customer behavior but currently generate negative contribution margin per order. Improving delivery efficiency, order economics, and operational costs will be important for sustainable growth.

**Project:** Zippto Night Owl Business Analytics  
**Created by:** Manish Gahane
