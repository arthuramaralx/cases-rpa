from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

class DriverManager:
    def __init__(self, headless=True):
        

        options = Options()

        if headless:
            options.add_argument("--headless=new")
            
        options.add_experimental_option("detach", True)
        options.add_argument("--start-maximized")
        options.add_argument("--disable-blink-features=AutomationControlled")

        self.driver = webdriver.Chrome(service=webdriver.ChromeService(ChromeDriverManager().install()), options=options)
        # self.driver = webdriver.Chrome(options=options)

    def get_driver(self):
        return self.driver

    def quit(self):
        self.driver.quit()