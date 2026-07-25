# 🚚 Logistics Supply Chain Analytics & Revenue Leakage Engine

An end-to-end data engineering and analytics solution designed to detect weight discrepancies, audit billing inaccuracies, and optimize carrier operations across high-volume freight routes.

---

## 📌 Problem Statement & Executive Summary

In high-volume supply chain operations, manual data entry errors, hub-level weighing inaccuracies, and uncalibrated carrier scales create significant financial leakage. Carrier billing disputes often arise when the **charged weight** recorded at origin hubs significantly deviates from the **actual weight** logged during transit.

### **Project Objective:**
To build an automated, scalable data pipeline that ingests raw logistics telemetry, cleans and normalizes operational anomalies using **Python**, loads processed data into a structured **PostgreSQL** database for advanced query analysis, and models business KPIs inside **Power BI** to provide executive visibility into revenue recovery opportunities.

---

## 🛠️ Tools & Technologies Used

| Layer | Tool / Technology | Purpose |
| :--- | :--- | :--- |
| **Data Ingestion & Cleaning** | **Python 3.x** | Core pipeline language |
| | **Pandas & NumPy** | Data manipulation, null handling, anomaly creation/cleaning |
| **Database & Warehousing** | **PostgreSQL** | Relational data warehouse storing normalized telemetry |
| | **pgAdmin 4** | Database administration and SQL query management |
| **Data Modeling & BI** | **Power BI Desktop** | Dashboard development and interactive reporting |
| | **DAX** | Writing explicit measures for dynamic business aggregation |
| **Version Control** | **Git & GitHub** | Project documentation and repository management |

---

## 🏗️ End-to-End Pipeline Architecture


+------------------+      +--------------------+      +-----------------------+      +-------------------+
|  Raw Telemetry   | ---> |   Python / Pandas  | ---> | PostgreSQL Warehouse  | ---> |  Power BI Dashboard|
|  (Synthetic CSV) |      | Cleaning & Ingest  |      | CTEs, Window Functions|      |  DAX & Heatmaps   |
+------------------+      +--------------------+      +-----------------------+      +-------------------+

---

## 💡 Key Analytical Insights & Analytical Queries

### 1. Revenue Recovery & Discrepancy Breakdown (PostgreSQL CTE)
* **Status Categorization:** Categorized shipments into `Overcharged`, `Undercharged`, and `Accurate` billing statuses based on calculated weight deltas.
* **Impact:** Identified operational hubs generating consistent billing discrepancies requiring scale re-calibration.

### 2. High-Risk Corridor Identification (Window Functions)
* Evaluated route-level risk by ranking origin-destination pairs using `DENSE_RANK()` based on aggregated discrepancy weights.

---

## 📊 Business Key Metrics (DAX & Power BI)

* **Total Shipments Processed:** 12,000 orders
* **Total Revenue Audited:** ₹7.02M INR
* **Anomaly Rate (%):** ~40% overall anomaly frequency across operational routes
* **Route Discrepancy Heatmap:** Highlights specific high-volume corridors contributing to freight cost leakage.

---

## 🚀 How to Run This Project Locally

1. **Clone the Repository:**
   ```bash
   git clone [https://github.com/Kapoor0001/logistics-supply-chain-analytics.git](https://github.com/Kapoor0001/logistics-supply-chain-analytics.git)
