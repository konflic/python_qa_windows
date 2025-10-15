import time

from selenium import webdriver

chrome = webdriver.Chrome()
chrome.get("https://konflic.github.io/examples/")

cookies = chrome.get_cookies()

print(cookies)

chrome.add_cookie({'name': 'TESSTSTSTS', 'value': 'TESSSSSSSSSSSSSSS'})

cookies = chrome.get_cookies()

chrome.delete_cookie("TESSTSTSTS")

chrome.delete_all_cookies()

time.sleep(20)

# saved_cookie = chrome.get_cookie("mda")
# saved_cookie["value"] = "0873247234723472984723098174092381740923874"
#
# chrome.add_cookie(cookie_dict=saved_cookie)
#
# chrome.quit()