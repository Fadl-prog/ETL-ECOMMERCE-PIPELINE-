# ETL-ECOMMERCE-MINI-PIPELINE

Retail / E-commerce ETL Pipeline  
Project Description  

This project is an end-to-end ETL pipeline built in Python for e-commerce data analysis. It extracts data from multiple CSV files, transforms and cleans it using pandas, and loads it into a relational database using SQLAlchemy with MySQL.  

The pipeline also generates analytical datasets such as:  

- revenue per category  
- products per customer  
- customer-product interactions  

Features  
- Multi-source CSV extraction (customers, products, orders)  
- Data cleaning (duplicates, missing values, validation)  
- Feature engineering (dates, categories, computed fields)  
- Aggregated analytics tables  
- Database loading with SQLAlchemy ORM  
- Foreign key relationships (customers ↔ orders ↔ products)  

Project Structure  
pipeline_ecommerce_analytics/  
│  
├── data/  
│   ├── customers.csv  
│   ├── products.csv  
│   └── orders.csv  
│  
├── models/  
│   └── db_models.py  
│  
├── pipeline/  
│   ├── extract.py  
│   ├── transform.py  
│   └── load.py  
│  
└── main.py  

ETL Pipeline Workflow  
1. Extract  

Reads multiple CSV files and loads them into pandas DataFrames.  

2. Transform  

Data cleaning and feature engineering:  

- Standardization of text fields  
- Email validation  
- Date parsing  
- Creation of derived features (order_month, order_year)  
- Aggregation tables for analytics  

3. Load  

Saves cleaned and transformed data into MySQL tables using SQLAlchemy.  

Example Transformations  
- Total price per order  
- Products per customer  
- Customers per product  
- Monthly sales analysis  

Database Schema  

Main tables:  

- customers  
- products  
- orders  

Analytics tables:  

- total_price_per_category  
- products_per_customer  
- customer_per_product  

Tech Stack  
- Python  
- pandas  
- SQLAlchemy  
- MySQL  
- CSV data sources  

Goal of the Project  

To simulate a real-world data engineering pipeline, from raw data ingestion to structured analytics storage, following ETL best practices.  

Possible Improvements  
- Add data visualization (Seaborn / Matplotlib)  
- Build dashboard with Streamlit  
- Add logging system  
- Add unit tests  
- Optimize schema with better normalization  

Author  

Project built as part of a learning journey in data engineering and analytics.
