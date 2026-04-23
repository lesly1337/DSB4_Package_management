#!/usr/bin/env python3
from bs4 import BeautifulSoup
import requests
import sys
import cloudscraper
import time
import pytest

def test_total_revenue(total_revenue_row, row_title):
    print("=========================================")
    try:
        assert total_revenue_row is not None
        print(f"TEST: Row is 'Total Revenue' - SUCCESS!")
    except AssertionError:
        print(f"TEST: Row is /'Total Revenue/' - FAILED (got {row_title} row instead)")
    print("=========================================")

def test_tuple(tuple_):
    print("=========================================")
    try:
        assert type(tuple_).__name__ == "tuple"
        print(f"TEST: Output container is tuple - SUCCESS!")
    except AssertionError:
        print(f"TEST: Output container is tuple - FAILED (got {type(tuple_).__name__} type instead)")
    print("=========================================")

def test_ticker(status_code):
    print("=========================================")
    try:
        assert status_code == 200
        print(f"TEST: Right ticker - SUCCESS!")
    except AssertionError:
        print(f"TEST: Right ticker - FAILED (got {status_code} status code)")
    print("=========================================")


def get_financial_data(ticker, row_title):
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
    test_ticker(response.status_code) #test
    soup = BeautifulSoup(response.text, 'html.parser')
    table = soup.find("div", class_="tableBody")
    if table:
        total_revenue_row = table.find("div", class_="rowTitle", title=row_title)
        test_total_revenue(total_revenue_row, row_title) #test 
        row = total_revenue_row.find_parent("div", class_="row")
        if row:
            title = total_revenue_row.get_text(strip=True)
            columns = row.find_all("div", class_="column")
            column_list = [row_title]
            for column in columns[1:]:
                column_list.append(column.get_text(strip=True))
            column_tuple = tuple(column_list)
            test_tuple(column_tuple)  #test 
            print(column_tuple)     
    time.sleep(5)
    
    

if __name__ == '__main__':
    ticker = sys.argv[1]
    row_title = sys.argv[2]
    get_financial_data(ticker, row_title)
    