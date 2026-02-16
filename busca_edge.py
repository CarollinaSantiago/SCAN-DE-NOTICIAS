from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# CONFIGURAÇÃO EDGE
edge_options = Options()
edge_options.use_chromium = True

driver = webdriver.Edge(options=edge_options)
wait = WebDriverWait(driver, 20)

try:
    # ABRIR SITE
    driver.get("https://www.diariodepernambuco.com.br/")  
    driver.maximize_window()

    time.sleep(3)

    termos = ["inundações", "enxurradas", "alagamentos"]

    for termo in termos:
        print(f"\nBuscando por: {termo}")

        # CAMPO DE BUSCA (ajuste o seletor se necessário)
        campo_busca = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='search'], input[type='text']"))
        )

        campo_busca.clear()
        campo_busca.send_keys(termo)
        campo_busca.send_keys(Keys.ENTER)

        time.sleep(3)

        # FILTRO DE ANO (caso exista no site)
        # Você precisará ajustar conforme a estrutura real da página
        anos = ["2020", "2021", "2022", "2023", "2024", "2025"]

        resultados = driver.find_elements(By.CSS_SELECTOR, "article, .resultado, .item")

        contador = 0
        for r in resultados:
            if contador >= 3:
                break

            texto = r.text.lower()

            if any(ano in texto for ano in anos):
                print("-" * 40)
                print(r.text[:300])  # imprime parte do resultado
                contador += 1

        if contador == 0:
            print("Nenhum resultado encontrado.")

        time.sleep(2)

finally:
    driver.quit()
