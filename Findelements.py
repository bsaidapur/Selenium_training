import time

from unicodedata import category

'Eg1: WAP to print footer elements '
# from selenium import webdriver
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver = webdriver.Chrome(opts)
#
# driver.get("https://demowebshop.tricentis.com/")
# time.sleep(2)
# driver.maximize_window()
# footer_elements = driver.find_elements('xpath', '//div[@class = "footer-menu-wrapper"]//a')
# # print(footer_elements.text)
# for ele in footer_elements:
#     print(ele.text)
#

'Eg2: WAP to print Categary list items'

from selenium import webdriver
opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver = webdriver.Chrome(opts)

driver.get("https://demowebshop.tricentis.com/")
time.sleep(2)
driver.maximize_window()
Category_listitems = driver.find_elements('xpath','//div[@class="block block-category-navigation"]//a')
# print(Category_listitems)
for ele in Category_listitems:
    print(ele.text)
