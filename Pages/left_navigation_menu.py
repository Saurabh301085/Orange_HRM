from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from Orange_HRM.Utilities.Base_page import orange_hrm_site


class Left_navigation(orange_hrm_site):
    admin_panel = (
        By.XPATH,
        "//span[normalize-space()='Admin']"
    )

    def click_left_nav(self):
        self.wait.until(EC.element_to_be_clickable(self.admin_panel)
                        ).click()
