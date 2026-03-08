
# Topic: Login Automation


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


driver = webdriver.Chrome()

driver.get("https://quotes.toscrape.com/login")



usernameInput = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "username"))
    )

usernameInput.send_keys("afra")




# grab the password input and send your password

passwordInput = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "password"))
    )


passwordInput.send_keys("09876")

# now grab the login button and click on it

loginButton = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "input[value='Login']"))
    )
loginButton.click()






time.sleep(5)