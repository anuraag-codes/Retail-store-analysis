# 🛒 Retail Store Sales Analysis

> **Data Fundamentals Project** | KIIT Deemed to be University  
> Subject: Data Fundamentals | Academic Year: 2025–26
> Done by: Anurag Sarkar
---

## 📋 Table of Contents
- [Problem Statement](#-problem-statement)
- [Proposed Solution](#-proposed-solution)
- [Dataset](#-dataset)
- [Project Structure](#-project-structure)
- [Tasks Completed](#-tasks-completed)
- [Key Findings](#-key-findings)
- [Visualizations](#-visualizations)
- [Technologies Used](#-technologies-used)
- [How to Run](#-how-to-run)

---

## 📌 Problem Statement

A retail company selling electronic products — **Laptops, Mobiles, Headphones, and Keyboards** — across stores in **Pune, Mumbai, and Nagpur** has been experiencing fluctuations in sales performance.

The management lacks data-driven insights to answer critical business questions:

- Which products are driving the most revenue?
- Which cities are performing better in terms of sales?
- Which product categories (Electronics vs Accessories) contribute most to revenue?
- How are sales trending over time?

Without these answers, the company cannot make informed decisions on product strategy, inventory management, or marketing allocation.

---

## 💡 Proposed Solution

This project performs a **comprehensive data analysis** of the company's historical sales records using three industry-standard tools:

| Tool | Purpose |
|------|---------|
| **SQL** | Query and aggregate data directly from the database |
| **Python (Pandas)** | Programmatic analysis, transformation, and summarization |
| **Excel** | Business-ready reporting with pivot tables and formatted summaries |

The analysis answers all management questions by computing revenue breakdowns by product, city, and category — and visualizes trends through bar charts, pie charts, and line graphs.

---

## 📊 Dataset

**File:** `data/sales_data.csv`

| Column | Type | Description |
|--------|------|-------------|
| `order_id` | Integer | Unique identifier for each order |
| `order_date` | Date | Date the order was placed |
| `city` | String | City where sale occurred (Pune / Mumbai / Nagpur) |
| `product` | String | Product name |
| `category` | String | Product category (Electronics / Accessories) |
| `quantity` | Integer | Number of units sold |
| `price` | Integer | Price per unit (₹) |

**Sample Data:**

```
order_id | order_date | city   | product    | category    | quantity | price
---------|------------|--------|------------|-------------|----------|------
1001     | 2025-01-10 | Pune   | Laptop     | Electronics | 2        | 50000
1002     | 2025-01-11 | Mumbai | Mobile     | Electronics | 3        | 20000
1003     | 2025-01-11 | Pune   | Headphones | Accessories | 5        | 2000
1004     | 2025-01-12 | Nagpur | Keyboard   | Accessories | 4        | 1500
1005     | 2025-01-13 | Mumbai | Laptop     | Electronics | 1        | 50000
```

---

## 📁 Project Structure

```
retail-sales-project/
│
├── README.md                       ← You are here
│
├── sql/
│   └── retail_sales_queries.sql    ← All SQL queries with expected outputs
│
├── python/
│   └── retail_sales_analysis.py    ← Python/Pandas analysis script
│
├── excel/
│   └── retail_sales_analysis.xlsx  ← Excel workbook (4 formatted sheets)
│
├── assets/
│   └── charts.png                  ← All 3 visualizations
│
└── docs/
    └── project_report.docx         ← Full project report
```

---

## ✅ Tasks Completed

### 1. SQL Tasks
| # | Task | Query |
|---|------|-------|
| 1 | Display all sales records | `SELECT * FROM sales_data` |
| 2 | Calculate total sales revenue | `SUM(quantity * price)` |
| 3 | Top-selling product by quantity | `GROUP BY product ORDER BY SUM(quantity) DESC` |
| 4 | City-wise total revenue | `GROUP BY city` |
| 5 | Category-wise revenue | `GROUP BY category` |
| 6 | Highest-value order | `ORDER BY (quantity * price) DESC LIMIT 1` |
| 7 | Average product price | `AVG(price)` |

### 2. Python (Pandas) Tasks
- [x] Load dataset and display first few rows (`df.head()`)
- [x] Check dataset structure (`df.info()`, `df.describe()`)
- [x] Create `total_sales` column (`quantity × price`)
- [x] Calculate total revenue
- [x] Identify the most sold product
- [x] Group sales by city
- [x] Calculate summary statistics by product

### 3. Excel Tasks
- [x] Import dataset and create `Total Sales` column
- [x] Sort products by highest sales value
- [x] Filter sales by city
- [x] Pivot Table: Product × City → Total Sales
- [x] Revenue summary sheets (Product, City, Category)

### 4. Visualization Tasks
- [x] Bar chart → Product vs Total Sales
- [x] Pie chart → Category sales distribution
- [x] Line chart → Sales trend by date

---

## 🔍 Key Findings

| Insight | Result |
|---------|--------|
| **Total Revenue** | ₹2,26,000 |
| **Highest Revenue Product** | Laptop (₹1,50,000 — 66.4% of total) |
| **Most Units Sold** | Headphones (5 units) |
| **Top City** | Mumbai & Pune (tied at ₹1,10,000 each) |
| **Best Category** | Electronics (₹2,10,000 — 92.9% of revenue) |
| **Highest Single Order** | Order #1001 — 2 Laptops from Pune (₹1,00,000) |
| **Average Product Price** | ₹24,700 |

### Business Recommendations
1. **Double down on Laptops** — they drive 66% of revenue despite fewer units sold.
2. **Nagpur underperforms** — only ₹6,000 in revenue; needs targeted marketing.
3. **Accessories have low revenue contribution** — consider bundling them with Electronics.
4. **Sales dip on Jan 12** — investigate potential stock or operational issues on that date.

---

## 📈 Visualizations

![Sales Analysis Charts](assets/charts.png)

*From left to right: Product Revenue Comparison | Category Distribution | Daily Sales Trend*

---

## 🛠️ Technologies Used

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-2.x-green?logo=pandas)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.x-orange)
![SQL](https://img.shields.io/badge/SQL-MySQL%2FSQLite-lightgrey?logo=mysql)
![Excel](https://img.shields.io/badge/Excel-xlsx-green?logo=microsoft-excel)

---

## ▶️ How to Run

### Python Script
```bash
# Install dependencies
pip install pandas matplotlib openpyxl xlsxwriter

# Run analysis
python python/retail_sales_analysis.py
```

### SQL Queries
```bash
# Run in any SQL environment (MySQL, SQLite, PostgreSQL)
# Open sql/retail_sales_queries.sql
# Execute queries top to bottom
```

### Excel
```
Open excel/retail_sales_analysis.xlsx in Microsoft Excel or LibreOffice Calc
The workbook contains 4 sheets:
  → Sales Data     (raw data + total_sales column)
  → Revenue Summary (products sorted by revenue)
  → City Analysis   (city-wise breakdown)
  → Category Analysis (category-wise breakdown)
```

---

## 👨‍💻 Author
Anurag Sarkar, 2305602
**KIIT Deemed to be University**  
Data Fundamentals Project — 2025–26  

---

> *This project was completed as part of the Data Fundamentals coursework. All analysis is based on the provided sample dataset.*
