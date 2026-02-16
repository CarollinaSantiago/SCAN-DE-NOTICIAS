import requests
from bs4 import BeautifulSoup

url = "https://www.diariodepernambuco.com.br/acervo/2000/01/01"  # exemplo
res = requests.get(url)
soup = BeautifulSoup(res.text, "html.parser")

# Supondo que os artigos estejam em <p>
textos = [p.get_text() for p in soup.find_all("p")]
noticia = "\n".join(textos)

print(noticia)
