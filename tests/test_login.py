import time

from Orange_HRM.Pages.HRM_login import hrm_login_dtls
from Orange_HRM.Pages import global_search
from Orange_HRM.Pages import Left_navigation


class Test_hrm_login:
    # @pytest.mark.skipif(reason="not required")
    def test_login_dtls_hrm(self, driver):
        login_page = hrm_login_dtls(driver)
        login_page.login("Admin", "admin123")
        # login_page.success_msg()

        dashboard = Left_navigation(driver)
        dashboard.click_left_nav()
        time.sleep(3)
        page = global_search(driver)
        page.search_users(
            username="Admin",
            role="Admin",
            emp_name="John Doe",
            s_status="Enabled"
        )
        time.sleep(3)
        print("program ended")