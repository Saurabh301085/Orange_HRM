from Orange_HRM.Utilities.Base_page import orange_hrm_site
from Orange_HRM.Utilities.Base_page import By


class global_search(orange_hrm_site):
    search_username = (By.XPATH, "//div[@class='oxd-input-group oxd-input-field-bottom-space']//div//input["
                                 "@class='oxd-input oxd-input--active']")
    user_role = (By.XPATH, "//div[@class='oxd-table-filter-area']//div[2]//div[1]//div[2]//div[1]//div[1]//div[1]")
    # select_user = (By.XPATH,"//div[@class='oxd-select-text-input'][normalize-space()='Admin']")
    employee_name = (
        By.XPATH,
        "//input[contains(@placeholder,'Type for hints')]"
    )
    status = (By.XPATH, "//div[contains(text(),'-- Select --')]")
    # select_status = (By.XPATH,"//div[@class='oxd-select-text-input'][normalize-space()='Enabled']")
    reset = (By.XPATH, "//button[normalize-space()='Reset']")
    search = (By.XPATH, "//button[normalize-space()='Search']")

    def search_users(self, username, role, emp_name, s_status):
        self.enter_text(self.search_username, username)
        ##click on the user role dropdown
        ##select value from the dropdown
        self.select_dropdown(self.user_role, role)
        ##enter employee name
        self.enter_text(self.employee_name, emp_name)

        ##click on the status dropdown
        ##select value from the dropdown
        self.select_dropdown(self.status, s_status)

        self.click_button(self.search)
