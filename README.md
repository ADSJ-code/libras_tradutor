# Dicionário de LIBRAS com CMS

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)

## Sumário

Esta é uma aplicação web full-stack desenvolvida com Python e Flask que funciona como um dicionário dinâmico e curado para a Língua Brasileira de Sinais (LIBRAS). O projeto possui uma interface pública para tradução de palavras e uma área de administração completa para a gestão do conteúdo.

Inicialmente concebido como um tradutor automático via API, o projeto evoluiu para um Sistema de Gestão de Conteúdo (CMS) para garantir a qualidade e a precisão das traduções, demonstrando a capacidade de adaptar uma solução técnica a desafios do mundo real.

---

## Funcionalidades Principais

* **Interface de Tradução Pública:** Uma página simples onde o público pode inserir uma palavra e ver o GIF correspondente, se este existir na base de dados.
* **Sistema de Gestão de Conteúdo (CMS):** Uma área de administração (`/admin`) onde o gestor do dicionário pode:
    * **Adicionar** novas palavras e os seus URLs de GIF.
    * **Visualizar** todas as traduções existentes.
    * **Editar** palavras ou URLs incorretos.
    * **Apagar** traduções.
* **Base de Dados Persistente:** Todas as traduções são guardadas numa base de dados MySQL, garantindo que os dados são permanentes e escaláveis.

---

## Stack de Tecnologias

* **Backend:** Python, com o micro-framework Flask.
* **Banco de Dados:** MySQL.
* **Frontend:** HTML5, CSS3.
* **Estilo Visual:** Pico.css.
* **Ambiente de Desenvolvimento:** Docker (para o serviço MySQL).

---

## Como Rodar o Projeto

1.  **Clone o repositório** e navegue para a pasta.
2.  **Inicie o servidor MySQL** via Docker e execute o script SQL para criar a base de dados `libras_db` e a tabela `traducoes`.
3.  **Crie e ative um ambiente virtual:**
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```
4.  **Instale as dependências:**
    ```bash
    pip install Flask mysql-connector-python
    ```
5.  **Configure as credenciais** da base de dados no arquivo `app.py`.
6.  **Execute a aplicação:**
    ```bash
    python3 app.py
    ```
7.  Acesse o tradutor em `http://127.0.0.1:5000` e a área de administração em `http://127.0.0.1:5000/admin`.