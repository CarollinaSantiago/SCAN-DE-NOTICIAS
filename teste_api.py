import requests
import zipfile
import io
import pandas as pd
from datetime import datetime, timedelta

# Período que queremos
start_date = "20200101"
end_date = "20200228"

# Palavra-chave e filtro geográfico
keywords = ["alagamento", "flood"]
location_filter = "Pernambuco"

# Lista para armazenar resultados
noticias = []

# Função para gerar datas
def daterange(start, end):
    current = start
    while current <= end:
        yield current
        current += timedelta(days=1)

start_dt = datetime.strptime(start_date, "%Y%m%d")
end_dt = datetime.strptime(end_date, "%Y%m%d")

for single_date in daterange(start_dt, end_dt):
    date_str = single_date.strftime("%Y%m%d")
    url = f"http://data.gdeltproject.org/gkg/{date_str}.gkg.csv.zip"
    print(f"Baixando {url} ...")
    try:
        response = requests.get(url, timeout=30)
        if response.status_code != 200:
            print(f"Arquivo não encontrado para {date_str}, pulando...")
            continue
        
        # Abrindo zip
        with zipfile.ZipFile(io.BytesIO(response.content)) as z:
            for filename in z.namelist():
                with z.open(filename) as f:
                    for line in f:
                        line_str = line.decode('utf-8', errors='ignore')
                        columns = line_str.split("\t")
                        if len(columns) < 5:
                            continue
                        text = columns[4]
                        # Filtra por palavra-chave e por Pernambuco
                        if any(word.lower() in text.lower() for word in keywords) and location_filter.lower() in text.lower():
                            noticias.append({
                                "date": date_str,
                                "url": columns[2],
                                "text": text
                            })
    except Exception as e:
        print(f"Erro ao processar {date_str}: {e}")

# Exporta para Excel
if noticias:
    df = pd.DataFrame(noticias)
    df.to_excel("noticias_alagamento_PE_jan_mar_2020.xlsx", index=False)
    print(f"{len(noticias)} notícias salvas em noticias_alagamento_PE_jan_mar_2020.xlsx")
else:
    print("Nenhuma notícia encontrada para o período.")
