from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from src.config import Settings
from src.utils.logger import setup_logger

logger = setup_logger(__name__)
settings = Settings()

class LinkedinTasks:
    def __init__(self, driver):
        self.logger = logger
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)
    def login(self):
        self.logger.info("Iniciando o processo de login...")
        self.driver.get(settings.TARGET_URL)
        self.wait.until(EC.visibility_of_element_located((By.XPATH, "//*[@id='username']")))
        self.driver.find_element(By.XPATH, "//*[@id='username']").send_keys(settings.LINKEDIN_USERNAME)
        self.driver.find_element(By.XPATH, "//*[@id='password']").send_keys(settings.LINKEDIN_PASSWORD)
        self.driver.find_element(By.XPATH, "//*[@type='submit']").click()

    def position_search(self, position):
        self.logger.info(f"Procurando por vagas de {position}...")
        self.wait.until(EC.visibility_of_element_located((By.XPATH, "//*[@aria-label[contains(., 'Vaga')]]")))
        self.driver.find_element(By.XPATH, "//*[@aria-label[contains(., 'Vaga')]]").click()
        self.wait.until(EC.visibility_of_element_located((By.XPATH, "//*[@placeholder='Cargo, competência ou empresa']")))
        self.driver.find_element(By.XPATH, "//*[@placeholder='Cargo, competência ou empresa']").send_keys(position)
        self.driver.find_element(By.XPATH, "//*[@placeholder='Cargo, competência ou empresa']").send_keys(Keys.ENTER)