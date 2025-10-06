from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep


driver = webdriver.Chrome()

driver.maximize_window()

driver.get("https://www.shrutiswellnesswave.com/")

driver.find_element(By.XPATH,"//input[@placeholder='9876543210']").send_keys("9806485648")
driver.find_element(By.XPATH,"//input[@type='password']").send_keys("123456")
driver.find_element(By.XPATH,"//button[@type='submit']").click()
sleep(3)
text_ = driver.find_element(By.XPATH,"//h2[text()='Sign In']/following-sibling::div[1]")
print(text_.text)