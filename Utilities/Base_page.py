from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class orange_hrm_site:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def scroll_webpage(self):
        self.driver.execute_script("window.scrollBy(0,250);")

    def take_screenshot(self, filename):
        file_path = f"./screenshots/{filename}.png"
        self.driver.save_screenshot(file_path)
        print(f"Screenshot saved: {file_path}")

    def enter_text(self, locator, text):
        self.wait.until(
            EC.visibility_of_element_located(locator)
        ).send_keys(text)

    def click_button(self, locator):
        self.wait.until(
            EC.element_to_be_clickable(locator)
        ).click()

    def get_text(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        ).text

    # Reusable dropdown method
    def select_dropdown(self, dropdown_locator, option_text):
        self.click_button(dropdown_locator)

        option = (
            By.XPATH,
            f"//div[@role='listbox']//span[normalize-space()='{option_text}']"
        )

        self.click_button(option)