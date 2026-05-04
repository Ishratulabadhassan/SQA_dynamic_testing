from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time

options = Options()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(options=options)

driver.get("https://www.wikipedia.org")

time.sleep(20)

title = driver.title
print("Page Title:", title)

if "Wikipedia" in title:
    print("Test Passed")
else:
    print("Test Failed")

driver.quit()