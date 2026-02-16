import pandas as pd

# Simulando 3 notícias de 2010 da Folha de São Paulo
noticias = [
    {
        "data": "2010-03-15",
        "titulo": "Chuvas intensas causam alagamentos em SP",
        "link": "https://www1.folha.uol.com.br/cotidiano/2010/03/xyz123.shtml",
        "resumo": "Fortes chuvas provocaram alagamentos em diversas regiões da capital paulista."
    },
    {
        "data": "2010-07-02",
        "titulo": "Alagamentos prejudicam trânsito no centro",
        "link": "https://www1.folha.uol.com.br/cotidiano/2010/07/abc456.shtml",
        "resumo": "As vias centrais ficaram parcialmente interditadas devido ao excesso de água nas ruas."
    },
    {
        "data": "2010-11-20",
        "titulo": "Defesa Civil alerta para enchentes em SP",
        "link": "https://www1.folha.uol.com.br/cotidiano/2010/11/def789.shtml",
        "resumo": "Autoridades alertam moradores para risco de enchentes após chuvas contínuas."
    }
]

# Criando DataFrame
df = pd.DataFrame(noticias)

# Organizando colunas
df = df[["data", "titulo", "link", "resumo"]]

# Salvando em Excel
arquivo_excel = "clipping_folha_2010.xlsx"
df.to_excel(arquivo_excel, index=False)

print(f"Planilha gerada com sucesso: {arquivo_excel}")
print(df)
