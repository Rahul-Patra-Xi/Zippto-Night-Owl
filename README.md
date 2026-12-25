# Zippto Night Owl: are late-night orders making or losing money?

Analysis of 16 weeks of orders from a 10-minute grocery app that launched midnight-to-4 AM delivery in 4 cities.

- Live dashboard: "https://rahul-patra-xi-zippto-night-owl-app-7blkup.streamlit.app/"
- Report (PDF): "https://drive.google.com/file/d/10c17fNJgzprYiVKxKwbPxSZT11CjklIi/view?usp=drive_link"
- Notebook: [Zippto_analysis.ipynb](Zippto_analysis.ipynb)

## Key findings (since launch, 28 September 2026)

- Night orders lose Rs 21.52 each after store cost; day orders earn Rs 97.17.
- Before store cost, a night order earns Rs 48.71.
- Free delivery raised night orders per user by 14.85% but cut night margin per user (before store cost) by 31%.
- The lift faded from about 37% in week 1 to zero in week 8.
- All four cities lose money at night. Bengaluru is closest to break-even.

## Files

| File | Purpose |
| `zippto_analysis.ipynb` | Cleaning, 12 questions, unit economics, experiment |
| `app.py` | Streamlit dashboard |
| `requirements.txt` | Dashboard dependencies |
| `orders_clean.csv` | Cleaned, delivered orders used by the dashboard |
| `experiment_assignment.csv` | Experiment group of each user |

## Method

- Converted UTC timestamps to IST before assigning night or day.
- Removed duplicate and test orders, standardised city names, and linked refunds to their original orders.
- Contribution margin = 22% of (GMV - discount) + delivery fee - rider cost - Rs 7 packaging - night store cost (Rs 2,300 per store per night).
- Refunds are not deducted from margin.

## How to run

Dashboard:

    pip install -r requirements.txt
    streamlit run app.py

Notebook: download the competition dataset, put the CSV files in the same folder, then run all cells. It also needs `numpy`, `scipy` and `matplotlib`.
