# Maven Market: Sales, Store and Product Analysis (Power BI)

A three-page Power BI report on Maven Market, a grocery chain with stores in the USA, Mexico and Canada, built from two years of data (1997–1998).

**Tools:** Power BI Desktop, Power Query (M), DAX

![Executive Overview](executive-overview.png)

## Summary

Revenue rose **112%** in 1998, from $565K to $1.20M, but most of that is not comparable growth. Canada and Mexico appear in the data only from 1998. In the USA, the one market present in both years, revenue grew **8.4%**. Gross margin held at about **59.7%**.

| Measure | 1997 | 1998 |
| --- | --- | --- |
| Revenue | $565,238 | $1,199,308 |
| Gross profit | $337,125 | $715,693 |
| Gross margin | 59.6% | 59.7% |
| Units sold | 266,773 | 566,716 |
| Return rate | 0.99% | 1.00% |
| Stores with sales | 13 | 24 |
| Buying customers | 5,581 | 8,060 |

## Questions I set out to answer

1. Is the business growing, and is that growth profitable?
2. What is behind the change in revenue?
3. How do countries, stores and member card tiers compare?
4. Which products drive revenue, and which are returned most?

## Findings

### Growth
- The 11 stores in Canada and Mexico contributed $587K in 1998 and have no 1997 sales, although their opening dates are all earlier. I treat this as a gap in data coverage, not as new stores.
- USA growth of 8.4% came from **higher spending per customer** ($101 to $110). The number of buying customers was flat (5,581 and 5,575).
- 4,799 of the 5,581 customers who bought in 1997 (86%) bought again in 1998.
- Among the 13 stores with both years, Stores 13 and 23 declined by 4–5%.
- Sales peak late in the year: average monthly revenue in November and December was about 21% above January–October, in both years.
- The target of previous month plus 5% was beaten in 8 of 23 months.

### Profitability and price
- Gross margin barely differs between price tiers (59.1% to 59.9% in 1998).
- Mid-priced products (above $1, up to $3) brought in about two-thirds of 1998 revenue, high-priced products 28% and low-priced 5%.

### Countries and stores

![Stores and Customers](stores-customers.png)

| 1998 | Canada | Mexico | USA |
| --- | --- | --- | --- |
| Revenue | $108K | $479K | $613K |
| Stores | 2 | 9 | 13 |
| Revenue per store | $54K | $53K | $47K |
| Revenue per customer | $78 | $433 | $110 |

- Canada's low total reflects its two stores. Its revenue per store is the highest.
- Mexico's customers spend about four times as much as USA customers. Stores 8 and 12 each earn about $87K from fewer than 100 customers. This is unusual and worth checking before acting on it.

### Customers
- Golden members spent the most per customer in 1998 ($163) and Silver the least ($134).
- Country mix affects these averages. Within the USA, Silver is still lowest ($100, against $109 for Normal). In Mexico and Canada, Silver and Normal are almost equal.

### Products and returns

![Products and Returns](products-returns.png)

- No brand dominates: the top 10 of 111 brands brought in about a quarter of 1998 revenue.
- Among the largest brands in 1998, Horatio (1.26%), Nationeel (1.18%) and Tri-State (1.10%) had return rates at least 10% above the company's 1.00%.
- Only **Horatio** was also high in 1997 (1.22%). Nationeel and Tri-State were below average that year.
- **Data issue:** four Small Grocery stores (Stores 2, 5, 14 and 22) have no return records in either year. Their returns may be missing, so the company return rate may be slightly understated.

## Recommendations

1. **Confirm data coverage** for Canada and Mexico in 1997, and returns recording at the four Small Grocery stores.
2. **Report like-for-like growth** alongside total growth.
3. **Review Stores 13 and 23** to understand their decline.
4. **Plan stock and staffing** for the November–December peak.
5. **Monitor Horatio's returns** and look for the products behind them.
6. **Review the Silver tier's benefits**, starting with the USA.
7. **Investigate Mexico's high spend per customer**, for example whether some accounts are bulk buyers.

## How I built it

### Data preparation (Power Query)
- Loaded eight CSV files and set data types, keeping codes such as postal codes and SKUs as text.
- Appended the 1997 and 1998 transactions into one table of 269,720 rows.
- Added columns for full name, birth year and children; discount price; full address and area code; and calendar attributes with weeks starting on Monday.

### Data model

```mermaid
flowchart TB
    Regions --> Stores
    Customers --> Transaction_Data
    Products --> Transaction_Data
    Stores --> Transaction_Data
    Calendar --> Transaction_Data
    Products --> Return_Data
    Stores --> Return_Data
    Calendar --> Return_Data
```

Nine one-to-many relationships with single-direction filtering. A second Calendar relationship, on `stock_date`, is kept inactive so that sales are reported by transaction date.

### Selected DAX

```dax
Total Revenue =
SUMX ( Transaction_Data,
    Transaction_Data[quantity] * RELATED ( Products[product_retail_price] ) )

Last Month Revenue =
CALCULATE ( [Total Revenue], DATEADD ( 'Calendar'[Date], -1, MONTH ) )

Company Return Rate =
CALCULATE ( [Return Rate], REMOVEFILTERS ( Products ) )

Return Flag =
IF ( [Return Rate] > 1.1 * [Company Return Rate], 1, 0 )
```

## What I learned

- The first active date relationship was on `stock_date`. It raised no error but would have dated every sale wrongly.
- My first `Weekend` column marked every day as a weekend, because I gave `IF` a number instead of a condition.
- Using `ALL` on the returns table also cleared the year filter. Removing filters from `Products` alone fixed it.

## Assumptions and limits

- The monthly target (previous month plus 5%) is my own assumption.
- Gross margin subtracts product cost only, not operating expenses.
- Return rate is units returned divided by units sold in the same period. Returns are not linked to individual sales or customers.
- A transaction row is one product line, not a shopping basket.
- The data has no currency field, so all amounts are shown as dollars without conversion.
- Blank `recyclable` and `low_fat` values are treated as "no".
- This is course data, so the findings describe the dataset and not a real company.

## Dataset

This report uses the Maven Market course dataset from [Maven Analytics Data Playground](https://mavenanalytics.io/data-playground). Download the Maven Market files from the original provider or a licensed copy you already have. Check the source's terms before redistributing data.

The source CSVs are excluded from this repository. The PBIX may contain an imported copy of the data.

### Refresh the report

1. Download and extract the CSV files into a local folder.
2. Open `Maven Market Final.pbix` in Power BI Desktop.
3. Select **Transform data** and update the **Source** step in each query to point to the matching local CSV file. You can also use **Data source settings** to change file paths where available.
4. Select **Close & Apply**, then **Refresh**.

The expected files are

```text
MavenMarket_Calendar.csv
MavenMarket_Customers.csv
MavenMarket_Products.csv
MavenMarket_Regions.csv
MavenMarket_Returns_1997-1998.csv
MavenMarket_Stores.csv
MavenMarket_Transactions_1997.csv
MavenMarket_Transactions_1998.csv
```

## Reproducing the figures

`checks.py` recalculates the findings from the CSV files with Python and pandas:

```
python checks.py path/to/csv-folder
```

## Credits

Dataset and project idea: Maven Analytics (Maven Market).

## Repository files

- Maven Market Final.pbix — Power BI Desktop report
- Three PNG screenshots — report pages
- checks.py — independent calculations from the source CSVs

Source CSVs are excluded. Obtain the Maven Market course dataset separately to reproduce the checks or refresh the report.
