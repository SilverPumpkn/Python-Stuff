import configparser
import requests, os
import pandas as py
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def main():
    config = configparser.ConfigParser()
    ini_path = os.path.join(os.getcwd(),'AutoGettyconfig.ini')
    # print(os.getcwd())
    config.read(ini_path)
    # print(idk)
    ch0 = config.get('Folders','Downloads')
    # print(ch0)

    driver = webdriver.Edge()
    driver.get("https://gettyimages-downloader.beatsnoop.com/")
    # print(driver.title)
    # print(data)
    # print(driver)
    urls = ["https://www.gettyimages.in/detail/news-photo/jihyo-momo-tzuyu-and-nayeon-of-twice-perform-on-the-runway-news-photo/2241304778"]
    
    for url in urls:
        box = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "input[name='url']"))
    )
        # box.clear()
        # box.send_keys(u)
        search = driver.find_element(By.ID, "textInput").click()
        search.send_keys("test")
        img = WebDriverWait(driver, 20).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "img.result"))
        )
        src = img.get_attribute("src")
        os.makedirs("downloads", exist_ok=True)
        with open(os.path.join("downloads", os.path.basename(src)), "wb") as f:
            f.write(requests.get(src).content)
    
    driver.quit()



if __name__ == "__main__":
    main()
