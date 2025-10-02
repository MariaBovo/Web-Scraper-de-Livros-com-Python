import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

def main():
    #Função principal que orquestra o processo de scraping.
    base_url = 'http://books.toscrape.com/catalogue/'
    current_url = base_url + 'page-1.html'

    titulos = []
    precos = []
    disponibilidades = []

    print("Iniciando o Web Scraping...")

    while current_url:
        print(f"Coletando dados da página: {current_url}")

        try:
            response = requests.get(current_url, timeout=10)
            response.raise_for_status()

        except requests.exceptions.RequestException as e:
            print(f"Erro ao acessar a URL {current_url}: {e}")
            break

        soup = BeautifulSoup(response.content, 'html.parser')
        livros_na_pagina = soup.find_all('article', class_='product_pod')

        if not livros_na_pagina:
            print("Nenhum livro encontrado nesta página. Finalizando.")
            break

        for livro in livros_na_pagina:
            titulo = livro.find('h3').find('a')['title']
            titulos.append(titulo)

            preco = livro.find('p', class_='price_color').get_text(strip=True)
            precos.append(preco)

            disponibilidade = livro.find('p', class_='instock availability').get_text(strip=True)
            disponibilidades.append(disponibilidade)

        next_button = soup.find('li', class_='next')
        if next_button:
            next_page_relative_url = next_button.find('a')['href']
            current_url = base_url + next_page_relative_url
        else:
            current_url = None

        time.sleep(0.2)

    print("\nColeta de dados finalizada. Criando o arquivo CSV...")

    df_livros = pd.DataFrame({
        'Titulo': titulos,
        'Preco': precos,
        'Disponibilidade': disponibilidades
    })

    df_livros.to_csv('catalogo_livros.csv', index=False, encoding='utf-8')

    print("Arquivo 'catalogo_livros.csv' criado com sucesso!")
    print(f"Total de {len(df_livros)} livros catalogados.")

if __name__ == '__main__':
    main()