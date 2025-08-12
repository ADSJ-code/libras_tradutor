import requests
from bs4 import BeautifulSoup
import mysql.connector
from mysql.connector import Error
import urllib.parse

def criar_conexao():
    try:
        conexao = mysql.connector.connect(
            host='localhost',
            database='libras_db',
            user='root',
            password='root1234'
        )
        return conexao
    except Error as e:
        print(f"Erro ao conectar ao MySQL: {e}")
        return None

def buscar_e_salvar_traducao(palavra):
    palavra_encoded = urllib.parse.quote(palavra)
    print(f"Procurando por '{palavra}'...")
    url = f"https://www.acessibilibras.com.br/dicionario/tp/{palavra_encoded}"
    
    try:
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, 'html.parser')
        
        video_tag = soup.find('video', {'id': 'my-video_html5_api'})
        
        if video_tag and video_tag.find('source'):
            gif_url = video_tag.find('source')['src']
            print(f"  -> Encontrado GIF: {gif_url}")
            
            conexao = criar_conexao()
            if conexao:
                cursor = conexao.cursor()
                query = "INSERT IGNORE INTO traducoes (palavra, url_gif) VALUES (%s, %s)"
                cursor.execute(query, (palavra, gif_url))
                conexao.commit()
                cursor.close()
                conexao.close()
                print(f"  -> Palavra '{palavra}' salva no banco de dados.")
                return True
        else:
            print(f"  -> Tradução para '{palavra}' não encontrada no site.")
            return False

    except requests.exceptions.RequestException as e:
        print(f"  -> Erro ao aceder à página para '{palavra}': {e}")
        return False

if __name__ == '__main__':
    lista_de_palavras = [
        'casa', 'carro', 'computador', 'amigo', 'familia', 
        'escola', 'trabalho', 'dinheiro', 'amor', 'feliz',
        'python', 'programar', 'brasil'
    ]
    
    palavras_adicionadas = 0
    for palavra in lista_de_palavras:
        if buscar_e_salvar_traducao(palavra):
            palavras_adicionadas += 1
    
    print(f"\nProcesso concluído! {palavras_adicionadas} novas palavras foram adicionadas ao seu dicionário.")