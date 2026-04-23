#!/usr/bin/env python3
from bs4 import BeautifulSoup
import requests
import sys
import cloudscraper
import time
if __name__ == '__main__':
    ticker = sys.argv[1]
    row_title = sys.argv[2]
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36"
    }
    scraper = cloudscraper.create_scraper(
        browser={
            'browser': 'chrome',
            'platform': 'windows',
            'mobile': False
        },
        delay=10
    )
    response = scraper.get(f'https://finance.yahoo.com/quote/{ticker.upper()}/financials', headers=headers, timeout=10)
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, 'html.parser')
        table = soup.find("div", class_="tableBody")
        if table:
            total_revenue_row = table.find("div", class_="rowTitle", title=row_title)
            if total_revenue_row:
                row = total_revenue_row.find_parent("div", class_="row")
                if row:
                    title = total_revenue_row.get_text(strip=True)
                    columns = row.find_all("div", class_="column")
                    column_list = [row_title]
                    for column in columns[1:]:
                        column_list.append(column.get_text(strip=True))
                    column_tuple = tuple(column_list)   
                    print(column_tuple)     
        time.sleep(5)
        
    else:
        print(response.status_code)
        raise ValueError("Wrong url")