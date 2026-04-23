#!/usr/bin/env python3
from bs4 import BeautifulSoup
import requests
import sys
import httpx
import time

if __name__ == '__main__':
    ticker = sys.argv[1]
    row_title = sys.argv[2]
    headers = {
       "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
        "Accept-Encoding": "gzip, deflate, br",
        "Referer": "https://www.google.com/",
    }
    with httpx.Client(headers=headers, timeout=30.0, follow_redirects=True) as client:
        response = client.get(f'https://finance.yahoo.com/quote/{ticker.upper()}/financials')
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
        else:
            print(response.status_code)
            raise ValueError("Wrong url")