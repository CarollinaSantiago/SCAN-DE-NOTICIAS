from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from openpyxl import Workbook
import time

TERMO = "alagamento"
JORNAIS = [
    "jc.com.br",
    "diariodepernambuco.com.br"
]
DATA_INICIO = "01/01/2025"
DATA_FIM = "15/02/2025"

# Configurações do Chrome
chrome_options = Options()
chrome_options.add_argument("--start-maximized")

# Inicia o navegador
driver = webdriver.Chrome(options=chrome_options)

# Cria planilha
wb = Workbook()
ws = wb.active
ws.append(["Data", "Link"])

def construir_query():
    sites = " OR ".join([f"site:{j}" for j in JORNAIS])
    return f"{TERMO} ({sites})"

try:
    query = construir_query()
    url = (
        "https://www.google.com/search?q="
        + query.replace(" ", "+")
        + f"&tbs=cdr:1,cd_min:{DATA_INICIO},cd_max:{DATA_FIM}"
    )

    print("\nAbrindo Google...")
    driver.get(url)

    # ⛔ PAUSA PARA CAPTCHA
    input("\nResolva o CAPTCHA no navegador e pressione ENTER aqui...")

    # Espera 2 segundos depois do CAPTCHA
    time.sleep(2)

    # Coleta resultados da primeira página
    resultados = driver.find_elements(By.CSS_SELECTOR, "div.g")

    if not resultados:
        print("Nenhum resultado encontrado nesta página.")
    else:
        for r in resultados:
            try:
                link = r.find_element(By.TAG_NAME, "a").get_attribute("href")
                snippet = r.text

                # tenta pegar alguma data no snippet
                data = "Data não encontrada"
                for linha in snippet.split("\n"):
                    if "/" in linha:
                        data = linha
                        break

                print(data, link)
                ws.append([data, link])
            except Exception:
                pass

    # Salva planilha somente depois da coleta
    wb.save("noticias_alagamento.xlsx")
    print("\nPlanilha salva como noticias_alagamento.xlsx")

finally:
    driver.quit()
