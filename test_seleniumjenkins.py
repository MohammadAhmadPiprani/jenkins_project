import time

from selenium import webdriver
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.service import Service
import pytest
def test_open():
    driver=webdriver.Firefox(service=Service(GeckoDriverManager().install()))
    driver.get("https://www.pexels.com/")
    driver.maximize_window()
    time.sleep(3)
    print(driver.title)
    driver.quit()
