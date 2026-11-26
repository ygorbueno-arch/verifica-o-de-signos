"""
Descubra seu Signo Zodiacal
Aplicação Flask + SQLite
Com registro de consultas dos usuários
"""

from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime, date
import sqlite3
import os

app = Flask(__name__)

DB_PATH = os.path.join(os.path.dirname(__file__), "signos.db")


def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def garantir_tabela_consultas():
    """Cria a tabela consultas caso ainda não exista."""
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS consultas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            data_nascimento TEXT NOT NULL,
            signo TEXT NOT NULL,
            data_consulta TEXT NOT NULL,
            ip TEXT
        )
    """)
    conn.commit()
    conn.close()


def descobrir_signo(data_str: str) -> dict | None:
    """Recebe data no formato YYYY-MM-DD e retorna o dicionário do signo."""
    try:
        data = datetime.strptime(data_str, "%Y-%m-%d")
    except ValueError:
        return None

    mes_dia = data.strftime("%m-%d")

    conn = get_db_connection()
    signos = conn.execute("SELECT * FROM signos").fetchall()
    conn.close()

    for signo in signos:
        inicio = signo["data_inicio"]
        fim = signo["data_fim"]

        if inicio > fim:  # Capricórnio cruza o ano
            if mes_dia >= inicio or mes_dia <= fim:
                return dict(signo)
        else:
            if inicio <= mes_dia <= fim:
                return dict(signo)

    return None


def salvar_consulta(data_nascimento: str, signo: str, ip: str | None = None):
    """Salva a consulta do usuário no banco."""
    garantir_tabela_consultas()
    conn = get_db_connection()
    conn.execute(
        """
        INSERT INTO consultas (data_nascimento, signo, data_consulta, ip)
        VALUES (?, ?, ?, ?)
        """,
        (
            data_nascimento,
            signo,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            ip,
        ),
    )
    conn.commit()
    conn.close()


def listar_consultas(limit: int = 50):
    """Retorna as últimas consultas registradas."""
    garantir_tabela_consultas()
    conn = get_db_connection()
    rows = conn.execute(
        """
        SELECT id, data_nascimento, signo, data_consulta, ip
        FROM consultas
        ORDER BY id DESC
        LIMIT ?
        """,
        (limit,),
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def estatisticas_signos():
    """Conta quantas vezes cada signo foi consultado."""
    garantir_tabela_consultas()
    conn = get_db_connection()
    rows = conn.execute(
        """
        SELECT signo, COUNT(*) as total
        FROM consultas
        GROUP BY signo
        ORDER BY total DESC
        """
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def cor_elemento(elemento: str) -> str:
    cores = {
        "fogo": "#ff6b35",
        "terra": "#2d6a4f",
        "ar": "#4cc9f0",
        "água": "#4361ee",
        "agua": "#4361ee",
    }
    return cores.get(elemento.lower(), "#6c757d")


@app.route("/")
def index():
    return render_template("index.html", max_date=date.today().isoformat())


@app.route("/resultado")
def resultado():
    data = request.args.get("data", "").strip()

    if not data:
        return redirect(url_for("index"))

    signo = descobrir_signo(data)

    if not signo:
        return redirect(url_for("index"))

    # Salva a consulta do usuário
    ip = request.headers.get("X-Forwarded-For", request.remote_addr)
    salvar_consulta(data, signo["nome"], ip)

    # Formata a data para exibição
    try:
        data_formatada = datetime.strptime(data, "%Y-%m-%d").strftime("%d/%m/%Y")
    except ValueError:
        data_formatada = data

    # Formata o período do signo
    try:
        inicio = datetime.strptime(signo["data_inicio"], "%m-%d").strftime("%d/%m")
        fim = datetime.strptime(signo["data_fim"], "%m-%d").strftime("%d/%m")
        periodo = f"{inicio} a {fim}"
    except ValueError:
        periodo = f"{signo['data_inicio']} a {signo['data_fim']}"

    caracteristicas = [c.strip() for c in signo["caracteristicas"].split(",")]
    cor_tema = cor_elemento(signo["elemento"])

    return render_template(
        "resultado.html",
        signo=signo,
        data_formatada=data_formatada,
        periodo=periodo,
        caracteristicas=caracteristicas,
        cor_tema=cor_tema,
    )


@app.route("/historico")
def historico():
    """Página com o histórico de consultas salvas."""
    consultas = listar_consultas(100)
    stats = estatisticas_signos()
    total = sum(s["total"] for s in stats)

    # Formata datas para exibição
    for c in consultas:
        try:
            c["data_nasc_fmt"] = datetime.strptime(
                c["data_nascimento"], "%Y-%m-%d"
            ).strftime("%d/%m/%Y")
        except ValueError:
            c["data_nasc_fmt"] = c["data_nascimento"]

        try:
            c["data_consulta_fmt"] = datetime.strptime(
                c["data_consulta"], "%Y-%m-%d %H:%M:%S"
            ).strftime("%d/%m/%Y %H:%M")
        except ValueError:
            c["data_consulta_fmt"] = c["data_consulta"]

    return render_template(
        "historico.html",
        consultas=consultas,
        stats=stats,
        total=total,
    )


if __name__ == "__main__":
    if not os.path.exists(DB_PATH):
        from criar_banco import criar_banco
        criar_banco()
    else:
        garantir_tabela_consultas()

    app.run(debug=True, host="0.0.0.0", port=5000)
