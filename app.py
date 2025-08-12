from flask import Flask, render_template, request, redirect, url_for
import mysql.connector
from mysql.connector import Error
from serpapi import GoogleSearch

app = Flask(__name__)

SERPAPI_API_KEY = "803fbfef3fb2e66272470b95d29fbd2c9035c1766cbf1e7718c7f3258ed717e2"
DB_PASSWORD = "root1234"

def criar_conexao():
    try:
        conexao = mysql.connector.connect(
            host='localhost',
            database='libras_db',
            user='root',
            password=DB_PASSWORD
        )
        return conexao
    except Error as e:
        print(f"Erro ao conectar ao MySQL: {e}")
        return None

def buscar_traducao_na_serpapi(palavra):
    print(f"Palavra '{palavra}' não encontrada no cache. A procurar na SerpApi...")
    params = {
        "q": f"{palavra} LIBRAS sinal gif",
        "engine": "google_images",
        "api_key": SERPAPI_API_KEY,
        "tbs": "itp:animated"
    }
    search = GoogleSearch(params)
    results = search.get_dict()
    gif_url = None
    if "images_results" in results and results["images_results"]:
        for image_result in results["images_results"]:
            image_url = image_result.get("original", "")
            if image_url.endswith(".gif"):
                gif_url = image_url
                print(f"  -> GIF encontrado: {gif_url}")
                break
    if not gif_url:
        print(f"  -> Não foi possível encontrar um GIF para '{palavra}' na SerpApi.")
    return gif_url

@app.route("/", methods=['GET', 'POST'])
def tradutor():
    palavra_usuario = None
    traducao_url = None
    conexao = criar_conexao()
    if not conexao:
        return "Erro: Não foi possível conectar à base de dados."
    if request.method == 'POST':
        palavra_usuario = request.form['palavra'].lower().strip()
        cursor = conexao.cursor(dictionary=True)
        query = "SELECT url_gif FROM traducoes WHERE palavra = %s"
        cursor.execute(query, (palavra_usuario,))
        resultado = cursor.fetchone()
        if resultado:
            traducao_url = resultado['url_gif']
            print(f"Palavra '{palavra_usuario}' encontrada no cache local.")
        else:
            traducao_url = buscar_traducao_na_serpapi(palavra_usuario)
            if traducao_url:
                insert_query = "INSERT INTO traducoes (palavra, url_gif) VALUES (%s, %s)"
                cursor.execute(insert_query, (palavra_usuario, traducao_url))
                conexao.commit()
                print(f"  -> Nova tradução para '{palavra_usuario}' guardada no cache.")
    cursor = conexao.cursor(dictionary=True)
    cursor.execute("SELECT * FROM traducoes ORDER BY palavra")
    todas_as_traducoes = cursor.fetchall()
    cursor.close()
    conexao.close()
    return render_template('index.html', palavra=palavra_usuario, traducao=traducao_url, dicionario=todas_as_traducoes)

@app.route("/admin", methods=['GET', 'POST'])
def admin():
    conexao = criar_conexao()
    if not conexao:
        return "Erro: Não foi possível conectar à base de dados."
    if request.method == 'POST':
        palavra = request.form['palavra'].lower().strip()
        url_gif = request.form['url_gif'].strip()
        cursor = conexao.cursor()
        query = "INSERT INTO traducoes (palavra, url_gif) VALUES (%s, %s)"
        cursor.execute(query, (palavra, url_gif))
        conexao.commit()
        cursor.close()
        return redirect(url_for('admin'))
    cursor = conexao.cursor(dictionary=True)
    cursor.execute("SELECT * FROM traducoes ORDER BY palavra")
    todas_as_traducoes = cursor.fetchall()
    cursor.close()
    conexao.close()
    return render_template('admin.html', dicionario=todas_as_traducoes)

@app.route("/edit/<int:id>", methods=['GET', 'POST'])
def edit(id):
    conexao = criar_conexao()
    if not conexao:
        return "Erro ao conectar à base de dados."
    cursor = conexao.cursor(dictionary=True)
    if request.method == 'POST':
        palavra = request.form['palavra'].lower().strip()
        url_gif = request.form['url_gif'].strip()
        update_query = "UPDATE traducoes SET palavra = %s, url_gif = %s WHERE id = %s"
        cursor.execute(update_query, (palavra, url_gif, id))
        conexao.commit()
        cursor.close()
        conexao.close()
        return redirect(url_for('admin'))
    select_query = "SELECT * FROM traducoes WHERE id = %s"
    cursor.execute(select_query, (id,))
    item_para_editar = cursor.fetchone()
    cursor.close()
    conexao.close()
    return render_template('edit.html', item=item_para_editar)

@app.route("/delete/<int:id>", methods=['POST'])
def delete(id):
    conexao = criar_conexao()
    if conexao:
        cursor = conexao.cursor()
        query = "DELETE FROM traducoes WHERE id = %s"
        cursor.execute(query, (id,))
        conexao.commit()
        cursor.close()
        conexao.close()
    return redirect(url_for('admin'))

if __name__ == '__main__':
    app.run(debug=True)