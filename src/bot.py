from src.tasks.linkedin import LinkedinTasks
from src.utils.logger import setup_logger
from src.utils.driver import DriverManager
from src.session import create_session
from src.config import Settings

logger = setup_logger(__name__)
settings = Settings()

def run():
    logger.info("Iniciando o bot...")
    driver = DriverManager(headless=False).get_driver()
    
    for tentative in range(settings.MAX_RETRIES):
        try:
            LinkedinTasks(driver).login()
            LinkedinTasks(driver).position_search(settings.POSITION)
            
            break
        
        except Exception as e:
            logger.error(f"Erro na tentativa {tentative + 1}: {e}")
        finally:
            # driver.quit()   
            pass
if __name__ == "__main__":
    run()