from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time

termos = ["inundações", "enxurradas", "alagamentos"]
anos = ["2020", "2021", "2022", "2023", "2024", "2025"]

options = Options()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(options=options)

def buscar(termo, ano):
    query = f"site:diariodepernambuco.com.br {termo} {ano}"

    driver.get("https://www.google.com")
    time.sleep(2)

    caixa = driver.find_element(By.NAME, "q")
    caixa.clear()
    caixa.send_keys(query)
    caixa.send_keys(Keys.RETURN)

    time.sleep(2)

    resultados = driver.find_elements(By.CSS_SELECTOR, "h3")

    print(f"\n🔎 {termo.upper()} — {ano}")

    count = 0
    for r in resultados:
        if count == 3:
            break

        try:
            titulo = r.text
            link = r.find_element(By.XPATH, "./ancestor::a").get_attribute("href")

            if "diariodepernambuco.com.br" in link:
                print("•", titulo)
                print(" ", link)
                print()
                count += 1

        except:
            pass


for termo in termos:
    for ano in anos:
        buscar(termo, ano)

print("\n✅ Finalizado")
input("Pressione ENTER para fechar...")

driver.quit()
