# Audible Web Scraping with Python & Scrapy

This project demonstrates how to scrape **500+ audiobooks** from Audible’s
**Science Fiction** category using **Python and Scrapy** in about **45 seconds**.

The focus of this project is not just data extraction, but handling
**real-world pagination issues** that often cause duplicate data.

---

## 📊 Data Collected

For each audiobook, the following data is extracted:

- Title  
- Author(s)  
- Length (Runtime)  
- Release Date  
- Price  

The final output is stored in a **CSV file**.

---

## 🛠️ Tech Stack

- Python  
- Scrapy  
- XPath  
- CSV Export  

---

## 🧠 Key Learnings

- Inspecting real websites using browser DevTools  
- Writing reliable XPath selectors  
- Handling multi-page pagination safely  
- Preventing duplicate scraping on the last page  
- Turning messy HTML into clean, structured data  

---

## Run the spider and export data to CSV:
scrapy crawl audiable -o booksdata.csv


```bash
pip install scrapy
