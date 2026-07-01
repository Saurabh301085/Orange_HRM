from Orange_HRM.Utilities.Base_page import orange_hrm_site
from Orange_HRM.Utilities.Base_page import By

class admin_management(orange_hrm_site):

    admin_navigation = (By.XPATH,"//a[@class='oxd-main-menu-item active']//span[1]")
    add_button = (By.XPATH,"(//button[normalize-space()='Add'])[1]")
    Username = (By.XPATH,"//input[@fdprocessedid='hbeyao']")
    Password = (By.XPATH,"(//input[@type='password'])[1]")
    confirm_pass = (By.XPATH,"//input[@fdprocessedid='sclwue']")

    def user_management(self):
