import time
from selenium import webdriver 
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Llegar a la pagina
chrome_options = Options()
chrome_options.add_argument("--start-maximized")
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service = service, options=chrome_options)
driver.get("https://ygoprodeck.com/")
# Llegar a la pagina
# time.sleep(9)
# driver.quit()

wait = WebDriverWait(driver, 10)
boton_deck = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="deck-nav-item"]/a/span')))
boton_deck.click()

# Categorias
boton_categorias = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="deck-categories"]/div[1]')))
boton_categorias.click()
# Categorias

# Intentar el clic en Tournament Meta Decks
boton_meta = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="deck-dropdown"]/div/div[2]/div/a[3]')))
boton_meta.click()

# Mantenemos abierto para inspeccionar
print("Llegamos con éxito. Revisa el navegador.")
input("Presiona Enter para finalizar el script y cerrar el navegador...")
driver.quit()

