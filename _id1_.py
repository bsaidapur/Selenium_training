import time

from selenium import webdriver
opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver = webdriver.Chrome(opts)

driver.get("https://www.saucedemo.com/")
time.sleep(2)
driver.find_element('id','user-name').send_keys('standard_user')
driver.find_element('id','password').send_keys("secret_sauce")
driver.find_element('id','login-button').click()
time.sleep(2)
driver.find_element('id','item_4_title_link').click()
time.sleep(1)
driver.find_element('id','logout_sidebar_link').click()
