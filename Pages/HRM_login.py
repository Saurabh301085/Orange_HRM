from Orange_HRM.Utilities.Base_page import orange_hrm_site
from Orange_HRM.Utilities.Base_page import By


class hrm_login_dtls(orange_hrm_site):
    Username = (By.NAME, "username")
    Password = (By.NAME, "password")
    login_button = (By.XPATH, "//button[@type='submit']")
    #login_msg = (By.XPATH, "//h6[contains(text(),'Dashboard')]")
    login_msg = (By.XPATH, "//h6[normalize-space()='Dashboard']")

    # def enter_username(self, name):
    #     # self.wait.until(EC.visibility_of_element_located(self.Username)
    #     #                 ).send_keys(name)
    #     self.enter_text(self.Username,name)
    #
    # def enter_password(self, pwd):
    #     # self.wait.until(EC.visibility_of_element_located(self.Password)
    #     #                 ).send_keys(pwd)
    #     self.enter_text(self.Password,pwd)
    # def submit_button(self):
    #     # self.wait.until(EC.element_to_be_clickable(self.login_button)
    #     #                 ).click()
    #     self.click_button(self.login_button)

    def login(self, username, password):
        self.enter_text(self.Username, username)
        self.enter_text(self.Password, password)
        self.click_button(self.login_button)

    # def success_msg1(self, expected_msg="Dashboard"):
    #     msg_element = self.wait.until(EC.title_is(*self.login_msg))
    #     assert expected_msg in msg_element.text
    #     print("login passed")

    # def success_msg(self, expected_msg="Dashboard"):
    #     # msg_element = self.wait.until(
    #     #     EC.visibility_of_element_located(self.login_msg)
    #     # )
    #     actual_msg = self.get_text(self.login_msg)
    #
    #     assert expected_msg == actual_msg.text
    #
    #     print("Login Passed")
