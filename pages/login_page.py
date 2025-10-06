

from selenium.webdriver.common.by import By
import allure

from pages.base_page import BasePage

class Login_page(BasePage):
    mobile_number_input = (By.XPATH,"//input[@placeholder='9876543210']")
    password_input = (By.XPATH,"//input[@type='password']")
    login_button = (By.XPATH,"//button[@type='submit']")
    login_with_otp_link = (By.XPATH,"//button[text()='Login with OTP']")
    sign_up_link = (By.XPATH,"//div[text()='Don’t have an account?']/a")
    error = (By.XPATH,"//div[text()='Invalid mobile number or password']")

    @allure.step("Mobile number send successfully: {phone_no}")
    def enter_mobile_number(self,phone_no):
        self.send_keys(self.mobile_number_input,phone_no)
        self.logger.info(f"mobile number entered: {phone_no} ")

    @allure.step("Entering the password: {password}")
    def enter_password_input(self,password):
        self.send_keys(self.password_input,password)
        self.logger.info(f"Password entered successfully: {password}")

    @allure.step("Clicking login button")
    def click_login_button(self):
        self.click(self.login_button)
        self.logger.info(f"Login Button clicked successfully")


    @allure.step("click on the signup link")
    def click_signup_link(self):
        self.click(self.sign_up_link)
        self.logger.info("clicking on signup link")

    @allure.step("Fetching text of error msg")
    def error_msg(self):
        text = self.get_text(self.error)
        self.logger.info("Error: login fail")
        return text



