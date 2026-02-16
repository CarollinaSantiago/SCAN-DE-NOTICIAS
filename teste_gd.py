import requests
import zipfile
import io
import pandas as pd

# Datas de teste
dates = ["20200101", "20200102", "20200103"]

keyword = "alagamento"
location = "Pernambuco"

results = []

for date_str in dates:
    url = f"http://data.gdeltproject.org/gkg/{date_str}.gkg.csv.zip"
    print(f"Baixando {url} ...")
    
    try:
        response = requests.get(url, timeout=30)
        if response.status_code != 200:
            print(f"Não encontrado: {date_str}")
            continue
        
        with zipfile.ZipFile(io.BytesIO(response.content)) as z:
            csv_filename = z.namelist()[0]
            with z.open(csv_filename) as csvfile:
                df = pd.read_csv(csvfile, sep="\t", header=None, encoding='utf-8', low_memory=False)
                
                # Colunas importantes do GDELT GKG
                # row[1] = Data
                # row[4] = Link da notícia
                # row[7] = Temas (Themes)
                # row[9] = Localizações (Locations)
                
                for _, row in df.iterrows():
                    link = str(row[4])
                    themes = str(row[7])
                    locations_field = str(row[9])
                    
                    if keyword.lower() in themes.lower() and location.lower() in locations_field.lower():
                        # Criar trecho legível: apenas o link + data
                        results.append({
                            "Data": pd.to_datetime(str(row[1]), format="%Y%m%d%H%M%S").date(),
                            "Link": link,
                            "Resumo": f"Notícia relacionada a {keyword} em {location}"
                        })
                        
        del df
        del response
        
    except Exception as e:
        print(f"Erro no dia {date_str}: {e}")

# Salvar resultados em Excel
if results:
    df_results = pd.DataFrame(results)
    df_results.to_excel("noticias_tratadas.xlsx", index=False)
    print(f"{len(results)} notícias salvas em noticias_tratadas.xlsx")
else:
    print("Nenhuma notícia encontrada para o período.")
