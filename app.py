from flask import Flask, render_template, jsonify

# Cria a aplicação Flask
app = Flask(__name__)


# ── Rota principal: serve a página HTML ──────────
@app.route("/")
def index():
    """Renderiza o template index.html que fica em templates/"""
    return render_template("index.html")


# ── Rota da API: retorna JSON para o JavaScript ──
@app.route("/api/mensagem")
def mensagem():
    """
    O JavaScript da página faz fetch('/api/mensagem').
    Python processa e devolve um JSON — essa é a
    comunicação entre Front End (HTML/JS) e Back End (Python).
    """
    dados = {
        "status": "ok",
        "mensagem": "Olá do Back End! 🐍 Python + Flask funcionando.",
        "tecnologia": "Flask 3.x",
        "linguagem": "Python 3"
    }
    return jsonify(dados)


# ── Inicia o servidor em modo de desenvolvimento ──
if __name__ == "__main__":
    # debug=True recarrega automaticamente ao salvar o arquivo
    app.run(debug=True, port=5000)
