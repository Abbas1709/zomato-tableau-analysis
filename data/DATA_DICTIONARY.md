# Data Dictionary — `data/raw/zomato_dataset.csv`

Grain: one row per **menu item** per restaurant (restaurant-level fields repeat on every row).

| Column | Type | Description | Notes |
|---|---|---|---|
| Restaurant Name | text | Restaurant name | 826 unique |
| Dining Rating | float | Dine-in rating | ~26% missing |
| Delivery Rating | float | Delivery rating | ~1% missing |
| Dining Votes | int | Number of dine-in votes | |
| Delivery Votes | int | Number of delivery votes | 0 for many rows |
| Cuisine | text | Cuisine category | Header has a trailing space (kept on purpose: the workbook references it) |
| Place Name | text | Locality / neighbourhood | |
| City | text | City | Raw values have a leading space; a few localities appear as cities (e.g. Banaswadi, Ulsoor) |
| Item Name | text | Menu item | |
| Best Seller | text | Badge/tag on item | Mixes badges (BESTSELLER, MUST TRY) with unrelated tags (e.g. "Not eligible for coupons"); ~77% blank |
| Votes | int | Votes for the item | |
| Prices | float | Item price (INR assumed, verify) | Max ~12,024; check outliers |

TODO: confirm source, collection date and currency.
