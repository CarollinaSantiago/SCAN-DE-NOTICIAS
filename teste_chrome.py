import requests
import xml.etree.ElementTree as ET
from openpyxl import Workbook

query = "site:diariodepernambuco.com.br alagamento Pernambuco 2020"
url = f"https://news.google.com/rss/search?q={query}&hl=pt-BR&gl=BR&ceid=BR:pt-419"

print("Consultando Google News RSS...")
print(url)

response = requests.get(url)
root = ET.fromstring(response.content)

wb = Workbook()
ws = wb.active
ws.append(["Título", "Data", "Link"])

contador = 0

for item in root.findall(".//item"):
    titulo = item.find("title").text
    link = item.find("link").text
    data = item.find("pubDate").text

    ws.append([titulo, data, link])
    contador += 1
    print("✔", titulo)

arquivo = "noticias_2020.xlsx"
wb.save(arquivo)

print("\nFinalizado.")
print("Total encontrado:", contador)
