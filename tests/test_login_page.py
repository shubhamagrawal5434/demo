import allure
import pytest

from pages.login_page import  Login_page
from tests.base_test import BaseTest
from config.environment import Environment

class TestShrutiLoginPage(BaseTest):
    @pytest.mark.smoke
    def test_valid_login(self):
        with allure.step("object created of login page"):
            login_page = Login_page(self.driver)
            self.logger.info("Successfully created the object of login_page")
        with allure.step("Creating obj: Environment and fetching necessary things"):
            env = Environment("shruti_login")
            url = env.get_base_url()
            no = env.get_phone()
            password = env.get_password()
            self.logger.info("creating object: env and fetching url and credentials")

        with allure.step("navigating to url"):
            login_page.navigate_to(url)
            self.logger.info("navigating to URL")
        with allure.step("number Entered"):
            login_page.enter_mobile_number(no)
            self.logger.info("Entered fetched phone number")
        with allure.step("password Entered"):
            login_page.enter_password_input(password)
            self.logger.info("Entered fetched Password")
        with allure.step("clicked login button"):
            login_page.click_login_button()
            self.logger.info("clicked on login button")
        print(self.driver.title)
        assert "Shruti's Wellness Wave" in self.driver.title , "unable to login"

    @pytest.mark.regression
    def test_invalid_phone_no(self):
        with allure.step("object created of login page"):
            login_page = Login_page(self.driver)
            self.logger.info("Successfully created the object of login_page")
        with allure.step("env created: calling its values"):
            env = Environment("shruti_login")
            url = env.get_base_url()
            no = "9876543210"
            password = env.get_password()
            self.logger.info("Creating the object of Environment class")
        with allure.step("navigating to url"):
            login_page.navigate_to(url)
            self.logger.info("navigating to URL")
        with allure.step("number Entered"):
            login_page.enter_mobile_number(no)
            self.logger.info("Entered fetched phone number")
        with allure.step("password Entered"):
            login_page.enter_password_input(password)
            self.logger.info("Entered fetched Password")
        with allure.step("clicked login button"):
            login_page.click_login_button()
            self.logger.info("clicked on login button")
        assert login_page.error_msg() == "Invalid mobile number or password", "logged in with invalid phone number"

    @pytest.mark.regression
    def test_invalid_password(self):
        with allure.step("object created of login page"):
            login_page = Login_page(self.driver)
            self.logger.info("Successfully created the object of login_page")
        with allure.step("env created: {env}"):
            env = Environment("shruti_login")
            url = env.get_base_url()
            no = env.get_phone()
            password = "10101010"
            self.logger.info("Creating the object of Environment class")

        with allure.step("navigating to url"):
            login_page.navigate_to(url)
            self.logger.info("navigating to URL")
        with allure.step("number Entered"):
            login_page.enter_mobile_number(no)
            self.logger.info("Entered fetched phone number")
        with allure.step("password Entered"):
            login_page.enter_password_input(password)
            self.logger.info("Entered fetched Password")
        with allure.step("clicked login button"):
            login_page.click_login_button()
            self.logger.info("clicked on login button")
        assert login_page.error_msg() == "Invalid mobile number or password", "loged in with invalid password"

    @pytest.mark.regression
    def test_empty_mobile_number(self):
        with allure.step("object created of login page"):
            login_page = Login_page(self.driver)
            self.logger.info("Successfully created the object of login_page")
        with allure.step("env created: {env}"):
            env = Environment("shruti_login")
            url = env.get_base_url()
            password = env.get_password()
            self.logger.info("Creating the object of Environment class")

        with allure.step("navigating to url"):
            login_page.navigate_to(url)
            self.logger.info("navigating to URL")
        with allure.step("password Entered"):
            login_page.enter_password_input(password)
            self.logger.info("Entered fetched Password")
        with allure.step("clicked login button"):
            login_page.click_login_button()
            self.logger.info("clicked on login button")
        validation_message = self.driver.execute_script("return arguments[0].validationMessage;",self.driver.find_element(
            "xpath","//input[@placeholder='9876543210']"))
        assert "Please fill in this field." in validation_message

    @pytest.mark.regression
    def test_empty_password(self):
        with allure.step("object created of login page"):
            login_page = Login_page(self.driver)
            self.logger.info("Successfully created the object of login_page")
        with allure.step("env created: {env}"):
            env = Environment("shruti_login")
            url = env.get_base_url()
            no = env.get_phone()
            self.logger.info("Creating the object of Environment class")

        with allure.step("navigating to url"):
            login_page.navigate_to(url)
            self.logger.info("navigating to URL")
        with allure.step("number Entered"):
            login_page.enter_mobile_number(no)
            self.logger.info("Entered fetched phone number")
        with allure.step("clicked login button"):
            login_page.click_login_button()
            self.logger.info("clicked on login button")
        validation_message = self.driver.execute_script("return arguments[0].validationMessage;",self.driver.find_element(
            "xpath","//input[@type='password']"))
        assert "Please fill in this field." in validation_message


    @pytest.mark.regression
    def test_empty_fields(self):
        with allure.step("object created of login page"):
            login_page = Login_page(self.driver)
            self.logger.info("Successfully created the object of login_page")
        with allure.step("env created: {env}"):
            env = Environment("shruti_login")
            url = env.get_base_url()
            self.logger.info("Creating the object of Environment class")

        with allure.step("navigating to url"):
            login_page.navigate_to(url)
            self.logger.info("navigating to URL")
        with allure.step("clicked login button"):
            login_page.click_login_button()
            self.logger.info("clicked on login button")
        validation_message = self.driver.execute_script("return arguments[0].validationMessage;",self.driver.find_element(
            "xpath","//input[@type='password']"))
        assert "Please fill in this field." in validation_message

    @pytest.mark.regression
    def test_signup_link(self):
        with allure.step("Creating object of login_page"):
            login_page = Login_page(self.driver)
            self.logger.info("creating object of login page")

        with allure.step("fetching and navigating to url"):
            env = Environment("shruti_login")
            url = env.get_base_url()
            login_page.navigate_to(url)
            self.logger.info("navigate url")

        with allure.step("clicked signup link button"):
            login_page.click_signup_link()
            self.logger.info("clicked on login button")
            register_btn = self.driver.find_element("xpath","//button[text()='Register']")
        assert register_btn.is_displayed(),"not landed to register page"


