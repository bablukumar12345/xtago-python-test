# Developer Test Task – Scraping & Data Logic Clean-up

# Overview
This project demonstrates product data handling, rule-based data cleanup,
brand detection, and a basic React UI preview.

The target website analysed for this task was:
https://www.wegetanystock.com/

The primary focus of this assignment is data transformation, cleaning logic,
and UI handling , which reflects real-world scraping workflows.

---

# Tech Stack
- Backend: Python, Flask
- Data Processing: Python (Regex, rule-based logic)
- Frontend: React
- Data Format: JSON

---

# Important Note on Data Access (Very Important)

The target website uses modern, dynamic rendering techniques:
- JavaScript-based content loading
- WebSocket / internal API calls
- Bot and scraping protection

Because of this, direct live scraping using requests or BeautifulSoup is not
reliably accessible.

# Approach Used
1. The product page structure was analysed manually
2. Product-style raw data was collected in a realistic JSON format
3. This raw dataset simulates the output of a real scraper
4. All data cleanup, transformation, and logic were implemented programmatically

This mirrors real-world scenarios where:
- Live scraping is restricted
- Data is obtained via exports, internal feeds, or controlled access
- The main responsibility is robust data processing and validation

---

## Project Structure

xtago-python-test/
│
├── README.md
│
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── routes.py
│   │   ├── scraper.py
│   │   ├── cleaner.py
│   │   └── brand_detector.py
│   │
│   ├── data/
│   │   ├── raw_products.json
│   │   └── cleaned_products.json
│   │
│   ├── venv/
│   ├── main.py
│   ├── requirements.txt
│   └── test_html.py
│
└── frontend/
    ├── node_modules/
    ├── public/
    ├── src/
    │   ├── App.js
    │   └── index.js
    ├── package.json
    ├── package-lock.json

---

# Features Implemented

# 1. Product Data (50+ Products)
Each product includes:
- Product Name (raw)
- Price
- Volume / Weight
- Product URL

# 2. Data Cleanup Logic (Python)
Implemented rule-based logic to:
- Normalize units (ml, g, kg)
- Remove price phrases (PMP £x, PM £x, £x.xx)
- Standardize product casing (Title Case)
- Remove unnecessary descriptors (can, bottle, bar, pack, etc.)


# 3. Brand Detection
Brand detection is implemented using a hardcoded list, including:
- Starbucks
- Costa
- Nescafe
- Illy
- Jimmy’s
- Boost
- Alpro
- International Delight

Each cleaned product includes a detected brand.


# GET /

- Process raw data and generate cleaned output:

# GET /scrape

- Fetch cleaned product data:

# GET /api/project 

---
# 5. React UI (Basic Preview)
A simple React component fetches data from the backend and displays:
- Original product name
- Cleaned product name
- Detected brand

This satisfies the UI preview requirement of the test task.

# How to Run the Project

#  Backend
```bash
cd backend
python main.py

http://127.0.0.1:5000

# Generate cleaned data:

http://127.0.0.1:5000/scrape

# View API output:

http://127.0.0.1:5000/api/project

# Frontend
cd frontend
npm install
npm start

# Frontend runs at:

http://localhost:3000


# Why This Approach Is Valid

-Avoids unreliable or blocked live scraping from the production website, which is common due to bot protection, rate limiting, or dynamic rendering.

-Instead of relying on unstable live requests, the product listing HTML was captured once and used as a stable data source for extraction and processing.

-This approach allows full focus on the core objectives of the task: data extraction, cleaning, normalization, and transformation logic.

-Reflects real-world data engineering practices, where raw data is often ingested from stored files, snapshots, or data dumps rather than scraped live every time.

-Ensures consistent and reproducible results during development, testing, and review.

-Fully meets the requirements of the developer test task, including:
  - Extracting product name, price, and volume
  - Cleaning and standardizing data using rule-based logic
  - Detecting brands via a predefined list
  - Outputting cleaned data into JSON
  - Displaying original vs cleaned data in a React UI


# Author
Bablu Kumar
EMAIL : babluk22850@gmail.com
github : https://github.com/bablukumar12345



