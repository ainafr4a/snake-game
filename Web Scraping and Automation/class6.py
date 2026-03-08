from selenium import webdriver
import time


driver = webdriver.Chrome()

driver.get("https://www.bbc.com/")

# give some time to load the page
time.sleep(1)

# slow down

current_position = 0
scroll_step = 200

# run an infinite loop to scroll down the page

while True:
    current_position += scroll_step #current position = 0 + 200 (currentposition + scrollstep)
    
    # scroll down to the current position
    driver.execute_script(f"window.scrollTo(0, {current_position})")
    
    # give time to load the page and observe the scroll
    time.sleep(0.3)
