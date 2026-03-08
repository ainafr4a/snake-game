
# Topic: Web scraping - collecting data from websites
# Libraries/Packages used: BeautifulSoup, Requests, Scrappy, Selenium etc


# Qs: Write a code to open any website taking user input

import webbrowser

url = input("Enter the website URL (like youtube.com): ")

full_url = f"https://{url}"

print("Opening the website..")

webbrowser.open(full_url)

print("Website opened successfully.")