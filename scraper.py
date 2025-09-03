import requests
from bs4 import BeautifulSoup

sites = {
    "Kabum": "https://www.kabum.com.br/busca/placa-de-video",
    "MercadoLivre": "https://lista.mercadolivre.com.br/placa-de-video"
}

for site, url in sites.items():
    print(f"Buscando em {site}...")
    try:
        r = requests.get(url)
        soup = BeautifulSoup(r.text, 'html.parser')
        produtos = soup.find_all('h2')[:5]  # pega os 5 primeiros nomes
        for p in produtos:
            print("-", p.get_text())
    except Exception as e:
        print("Erro:", e)