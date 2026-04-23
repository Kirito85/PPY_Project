BILL ANALYZER

PROJECT DESCRIPTION

Bill Analyzer is a Python console application for analyzing personal financial expenses stored in a CSV file.  

It allows users to:
- Load bills from a file
- Analyze spending by category
- Detect unusual expenses (anomalies)
- Show monthly spending trends
- Generate structured reports in JSON format

The project demonstrates object-oriented programming and advanced Python features such as decorators, generators, regex, file handling, and data analysis techniques.

FEATURES

DATA ANALYSIS
- Total spending calculation
- Category-wise breakdown
- Top spending category detection
- Monthly trend analysis per category

ANOMALY DETECTION
- Detects unusually high expenses
- Uses category-based average comparison for accuracy

FILE HANDLING
- Loads data from CSV files
- Saves analysis report in JSON format

PYTHON CONCEPTS USED
- OOP
- Functions and lambda expressions
- Custom decorators (logging function calls)
- Generators (efficient filtering)
- List / Dict / Set comprehensions
- Regular expressions (date validation)
- Exception handling (custom exceptions)
- Context managers (with statement)

PROJECT STRUCTURE

bill_analyzer/
│
├── main.py              → CLI menu (program entry point)
├── bill.py              → Bill class definition
├── analyzer.py         → Data analysis logic
├── utils.py            → Helpers, decorator, regex validation
├── storage.py          → File loading & JSON export
├── exceptions.py       → Custom exceptions
│
├── data/
│   ├── bills.csv       → Input dataset
│   └── report.json     → Generated output report
│
└── README.txt

HOW TO RUN


Requirements:
- Python 3.10+

Run program:
python main.py

INPUT FORMAT (CSV)

date,category,amount,description
2025-01-01,food,25.5,McDonalds
2025-01-02,transport,10,Uber

OUTPUT

Console provides:
- Total spending
- Category breakdown
- Sorted bills
- Anomaly detection
- Monthly trends

JSON report includes:
- Total spending
- Category summary
- List of categories
- Detected anomalies


ERROR HANDLING

- Custom exception for invalid bill format
- Regex validation for date format
- Safe file handling using "with"
- Prevents analysis on empty dataset

DESIGN DECISIONS

- Category-based anomaly detection for better accuracy
- Modular structure for readability and maintenance
- Generator used for efficient filtering
- Object-oriented design for scalability


FUTURE IMPROVEMENTS

- Add graphs (matplotlib visualization)
- Add budget limits and alerts
- Add database support (SQLite)
- Add GUI interface (Tkinter or web app)


AUTHOR - s35602 Mykhailo Naradka

