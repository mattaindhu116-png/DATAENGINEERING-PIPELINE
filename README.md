# 🚀 Data Engineering Pipeline using Python

A beginner-friendly **Data Engineering Pipeline** project built with Python that demonstrates the **ETL (Extract, Transform, Load)** process. This project reads sales data from a CSV file, transforms it by calculating business metrics, and stores the processed data in an SQLite database.

---

## 📌 Project Overview

This project simulates a simple data engineering workflow by:

* Extracting data from a CSV file.
* Cleaning and transforming the data.
* Calculating Total Sales, GST, and Net Amount.
* Loading the processed data into an SQLite database.
* Generating a summary report.

---

## ✨ Features

* 📂 Reads data from a CSV file
* 🧹 Cleans and transforms the dataset
* 💰 Calculates Total Sales
* 📊 Calculates GST (18%)
* 🧾 Calculates Net Amount
* 🗄️ Stores processed data in SQLite
* 📈 Displays a summary report
* ⚡ Beginner-friendly ETL implementation

---

## 🛠️ Technologies Used

* Python 3
* Pandas
* SQLite3
* Datetime Module

---

## 📁 Project Structure

```text
DATAENGINEERING-PIPELINE/
│
├── pipeline.py
├── sales_data.csv
├── sales_database.db
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/mattaindhu116-png/DATAENGINEERING-PIPELINE.git
```

### 2. Navigate to the project

```bash
cd DATAENGINEERING-PIPELINE
```

### 3. Install the required library

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Project

```bash
python pipeline.py
```

---

## 📊 ETL Workflow

### 1️⃣ Extract

* Reads sales data from `sales_data.csv`

### 2️⃣ Transform

* Removes duplicate records
* Handles missing values
* Calculates:

  * Total Sales
  * GST (18%)
  * Net Amount
* Adds processing timestamp

### 3️⃣ Load

* Stores processed data in `sales_database.db`
* Creates the `Sales_Report` table

---

## 🖥️ Sample Output

```text
============================================================
        DATA ENGINEERING PIPELINE
============================================================

STEP 1 : Extracting Data

STEP 2 : Transforming Data

STEP 3 : Loading Data into SQLite

Data successfully loaded into SQLite Database.

Generating Report...

Total Products : 5
Total Revenue : 207680.0

Highest Selling Product
Product : Laptop
Revenue : 118000.0

Pipeline Executed Successfully.
============================================================
```

---

## 📚 Learning Outcomes

This project demonstrates:

* ETL (Extract, Transform, Load)
* CSV File Handling
* Data Cleaning
* Data Transformation
* Database Integration
* SQLite Database Operations
* Python Programming
* Basic Data Engineering Concepts

---

## 🚀 Future Enhancements

* Support Excel and JSON files
* Connect to MySQL or PostgreSQL
* Add data visualization dashboards
* Automate pipeline execution
* Generate PDF reports
* Build a Flask web dashboard

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome. Feel free to fork the repository and submit a pull request.

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Matta Indhu**

GitHub: https://github.com/mattaindhu116-png

⭐ If you found this project useful, consider giving it a star on GitHub!
