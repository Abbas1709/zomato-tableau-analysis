# Zomato Restaurant & Menu Analysis — Tableau Dashboard

An interactive Tableau dashboard exploring restaurant ratings, pricing, cuisine popularity and bestseller patterns across 826 restaurants in 13 Indian cities.

![Dashboard preview](image.png)

## Business questions

- How are restaurants and menu items distributed across cities and cuisines?
- Is there a relationship between price and delivery rating?
- Which price segment is most likely to carry a "bestseller" tag?
- How clean is the raw data, and what needed fixing before analysis?

## Dataset

- 101,530 menu-item rows (after cleaning) across 826 restaurants, 13 cities and 48 cuisines
- Source: [Zomato Restaurants Dataset for Metropolitan Areas](https://www.kaggle.com/datasets/narsingraogoud/zomato-restaurants-dataset-for-metropolitan-areas) by narsingraogoud, Kaggle. Originally scraped from Zomato, covering 13 major Indian metropolitan areas.
- Full column list and known quirks: [`data/DATA_DICTIONARY.md`](data/DATA_DICTIONARY.md)

## Data cleaning

The raw file (`data/raw/zomato_dataset.csv`, 123,657 rows) had three issues, fixed in [`scripts/clean_data.py`](scripts/clean_data.py) and reflected in `data/processed/zomato_clean.csv`:

1. **22,127 exact duplicate rows (18%)** — removed, since they inflated every count and total.
2. **Leading/trailing whitespace** in text fields (e.g. `" Hyderabad"` vs `"Hyderabad"`) — trimmed, so Tableau stopped treating the same value as two different members.
3. **Four shopping-mall names stored as cities** (Banaswadi, Ulsoor, Magrath Road, Malleshwaram — all Bangalore malls, mapped via a `City Clean` calculated field in the workbook) — the raw city count read 17; the real count is 13.

## Key findings

- **Mid-Range items (₹150–300) are the most likely to be tagged a bestseller**, at a 10.9% rate, versus 8.7–8.9% for the other three price segments. The gap is real but modest, about two percentage points.
- **Beverages dominate the menu**, with 32,818 items (the largest single cuisine category), nearly 3x the next-largest category, Pizza (12,383 items).
- **Price and delivery rating show no strong relationship** — the scatter plot is a dense, flat cloud from ₹0–1,100, with a handful of high-priced outliers above ₹600 that don't rate noticeably higher or lower than cheaper items.
- Across the cleaned dataset: average delivery rating is 3.96/5, and the average menu item price is ₹243.7.

*Note: "bestseller" here reflects Zomato's own badge on an item, not actual sales volume — budget items average more votes per item (26.6) than any other segment, despite a slightly lower bestseller rate.*

## Dashboard contents

- 6 KPI cards: Restaurants, Cities, Avg. Delivery Rating, Cuisines, Menu Items, Avg. Item Price
- Map: restaurant distribution by city
- Bar chart: cuisine popularity by menu item count
- Scatter plot: average price vs. average delivery rating
- Bar chart: bestseller rate by price segment
- Filters: City, Best Seller tag, Is Bestseller

## How to open

1. Install [Tableau Public](https://public.tableau.com/) (free) or Tableau Desktop.
2. Open `dashboard/zomato_dashboard.twbx` — the data is embedded as an extract, so it opens with no setup.
3. To refresh from source data: Data Source tab → Edit Connection → point at `data/raw/zomato_dataset.csv`, then re-run the cleaning script and point Tableau at `data/processed/zomato_clean.csv` instead.

## Reproduce the cleaning

```bash
pip install pandas
python scripts/clean_data.py
```

Trims whitespace and removes exact duplicate rows. Column names and order are kept identical to the raw file so the cleaned CSV drops into the existing workbook with no broken fields. Raw data is never modified.

## Repo structure

```
├── dashboard/   Tableau packaged workbook (zomato_dashboard.twbx)
├── data/
│   ├── raw/           original CSV, untouched
│   ├── processed/      cleaned CSV
│   └── DATA_DICTIONARY.md
├── scripts/clean_data.py
└── image.png    dashboard screenshot
```

## Tools

Tableau Public, Python (pandas)

## Author
Abbas N
[www.linkedin.com/in/n-abbas-8aa9a1276](https://www.linkedin.com/in/n-abbas-8aa9a1276)
