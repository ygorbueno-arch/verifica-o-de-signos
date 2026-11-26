"""
Script para criar e popular o banco SQLite com os 12 signos zodiacais.
Execute uma vez: python criar_banco.py
"""

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "signos.db")

SIGNOS = [
    {
        "nome": "Áries",
        "data_inicio": "03-21",
        "data_fim": "04-19",
        "elemento": "Fogo",
        "planeta_regente": "Marte",
        "qualidade": "Cardinal",
        "descricao": "Áries é o primeiro signo do zodíaco, simbolizando o início, a energia e a coragem. Pessoas de Áries são impulsivas, lideram com facilidade e têm grande determinação.",
        "caracteristicas": "Corajoso, impulsivo, energético, competitivo, independente, sincero, impaciente",
        "compatibilidade": "Leão, Sagitário, Gêmeos, Aquário",
        "cor": "Vermelho",
        "pedra": "Diamante",
        "icone": "♈"
    },
    {
        "nome": "Touro",
        "data_inicio": "04-20",
        "data_fim": "05-20",
        "elemento": "Terra",
        "planeta_regente": "Vênus",
        "qualidade": "Fixo",
        "descricao": "Touro representa a estabilidade, o prazer sensorial e a perseverança. Taurinos são práticos, leais e apreciam o conforto e a segurança material.",
        "caracteristicas": "Persistente, leal, sensual, paciente, possessivo, teimoso, confiável",
        "compatibilidade": "Virgem, Capricórnio, Câncer, Peixes",
        "cor": "Verde",
        "pedra": "Esmeralda",
        "icone": "♉"
    },
    {
        "nome": "Gêmeos",
        "data_inicio": "05-21",
        "data_fim": "06-20",
        "elemento": "Ar",
        "planeta_regente": "Mercúrio",
        "qualidade": "Mutável",
        "descricao": "Gêmeos é o signo da comunicação, da dualidade e da curiosidade intelectual. Geminianos são versáteis, sociáveis e sempre em busca de novidades.",
        "caracteristicas": "Comunicativo, versátil, curioso, inteligente, inconstante, nervoso, adaptável",
        "compatibilidade": "Libra, Aquário, Áries, Leão",
        "cor": "Amarelo",
        "pedra": "Ágata",
        "icone": "♊"
    },
    {
        "nome": "Câncer",
        "data_inicio": "06-21",
        "data_fim": "07-22",
        "elemento": "Água",
        "planeta_regente": "Lua",
        "qualidade": "Cardinal",
        "descricao": "Câncer é o signo da emoção, do lar e da proteção. Cancerianos são sensíveis, intuitivos e profundamente ligados à família e às memórias.",
        "caracteristicas": "Emotivo, protetor, intuitivo, maternal, temperamental, nostálgico, leal",
        "compatibilidade": "Escorpião, Peixes, Touro, Virgem",
        "cor": "Prata / Branco",
        "pedra": "Pérola",
        "icone": "♋"
    },
    {
        "nome": "Leão",
        "data_inicio": "07-23",
        "data_fim": "08-22",
        "elemento": "Fogo",
        "planeta_regente": "Sol",
        "qualidade": "Fixo",
        "descricao": "Leão simboliza a criatividade, o orgulho e a generosidade. Leoninos são carismáticos, dramáticos e nascidos para brilhar e liderar.",
        "caracteristicas": "Generoso, criativo, orgulhoso, confiante, dramático, leal, vaidoso",
        "compatibilidade": "Áries, Sagitário, Gêmeos, Libra",
        "cor": "Dourado / Laranja",
        "pedra": "Rubi",
        "icone": "♌"
    },
    {
        "nome": "Virgem",
        "data_inicio": "08-23",
        "data_fim": "09-22",
        "elemento": "Terra",
        "planeta_regente": "Mercúrio",
        "qualidade": "Mutável",
        "descricao": "Virgem representa a análise, o serviço e a busca pela perfeição. Virginianos são detalhistas, práticos e têm grande senso crítico.",
        "caracteristicas": "Analítico, metódico, perfeccionista, trabalhador, crítico, humilde, reservado",
        "compatibilidade": "Touro, Capricórnio, Câncer, Escorpião",
        "cor": "Bege / Marrom",
        "pedra": "Safira",
        "icone": "♍"
    },
    {
        "nome": "Libra",
        "data_inicio": "09-23",
        "data_fim": "10-22",
        "elemento": "Ar",
        "planeta_regente": "Vênus",
        "qualidade": "Cardinal",
        "descricao": "Libra é o signo do equilíbrio, da harmonia e dos relacionamentos. Librianos valorizam a justiça, a beleza e a diplomacia.",
        "caracteristicas": "Diplomático, justo, charmoso, indeciso, sociável, refinado, pacífico",
        "compatibilidade": "Gêmeos, Aquário, Leão, Sagitário",
        "cor": "Rosa / Azul claro",
        "pedra": "Opala",
        "icone": "♎"
    },
    {
        "nome": "Escorpião",
        "data_inicio": "10-23",
        "data_fim": "11-21",
        "elemento": "Água",
        "planeta_regente": "Plutão / Marte",
        "qualidade": "Fixo",
        "descricao": "Escorpião simboliza a intensidade, a transformação e o mistério. Escorpianos são profundos, passionais e possuem grande força de vontade.",
        "caracteristicas": "Intenso, misterioso, apaixonado, determinado, ciumento, vingativo, leal",
        "compatibilidade": "Câncer, Peixes, Virgem, Capricórnio",
        "cor": "Vermelho escuro / Preto",
        "pedra": "Topázio",
        "icone": "♏"
    },
    {
        "nome": "Sagitário",
        "data_inicio": "11-22",
        "data_fim": "12-21",
        "elemento": "Fogo",
        "planeta_regente": "Júpiter",
        "qualidade": "Mutável",
        "descricao": "Sagitário representa a expansão, a liberdade e a busca pelo conhecimento. Sagitarianos são otimistas, aventureiros e filosóficos.",
        "caracteristicas": "Otimista, aventureiro, sincero, filosófico, impulsivo, livre, generoso",
        "compatibilidade": "Áries, Leão, Libra, Aquário",
        "cor": "Roxo / Azul",
        "pedra": "Turquesa",
        "icone": "♐"
    },
    {
        "nome": "Capricórnio",
        "data_inicio": "12-22",
        "data_fim": "01-19",
        "elemento": "Terra",
        "planeta_regente": "Saturno",
        "qualidade": "Cardinal",
        "descricao": "Capricórnio é o signo da ambição, da disciplina e da responsabilidade. Capricornianos são práticos, persistentes e focados em conquistar objetivos a longo prazo.",
        "caracteristicas": "Ambicioso, disciplinado, responsável, paciente, reservado, pessimista, leal",
        "compatibilidade": "Touro, Virgem, Escorpião, Peixes",
        "cor": "Preto / Marrom escuro",
        "pedra": "Ônix",
        "icone": "♑"
    },
    {
        "nome": "Aquário",
        "data_inicio": "01-20",
        "data_fim": "02-18",
        "elemento": "Ar",
        "planeta_regente": "Urano / Saturno",
        "qualidade": "Fixo",
        "descricao": "Aquário simboliza a inovação, a humanidade e a originalidade. Aquarianos são visionários, independentes e preocupados com o coletivo.",
        "caracteristicas": "Independente, original, humanitário, intelectual, rebelde, distante, visionário",
        "compatibilidade": "Gêmeos, Libra, Áries, Sagitário",
        "cor": "Azul elétrico / Turquesa",
        "pedra": "Ametista",
        "icone": "♒"
    },
    {
        "nome": "Peixes",
        "data_inicio": "02-19",
        "data_fim": "03-20",
        "elemento": "Água",
        "planeta_regente": "Netuno / Júpiter",
        "qualidade": "Mutável",
        "descricao": "Peixes é o signo da sensibilidade, da intuição e da compaixão. Piscianos são sonhadores, empáticos e possuem grande conexão com o mundo espiritual.",
        "caracteristicas": "Empático, intuitivo, artístico, sonhador, escapista, sensível, compassivo",
        "compatibilidade": "Câncer, Escorpião, Touro, Capricórnio",
        "cor": "Verde-água / Lilás",
        "pedra": "Aquamarine",
        "icone": "♓"
    },
]


def criar_banco():
    # Remove banco antigo se existir
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE signos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL UNIQUE,
            data_inicio TEXT NOT NULL,
            data_fim TEXT NOT NULL,
            elemento TEXT NOT NULL,
            planeta_regente TEXT NOT NULL,
            qualidade TEXT NOT NULL,
            descricao TEXT NOT NULL,
            caracteristicas TEXT NOT NULL,
            compatibilidade TEXT NOT NULL,
            cor TEXT NOT NULL,
            pedra TEXT NOT NULL,
            icone TEXT NOT NULL
        )
    """)

    # Tabela para salvar as consultas dos usuários
    cursor.execute("""
        CREATE TABLE consultas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            data_nascimento TEXT NOT NULL,
            signo TEXT NOT NULL,
            data_consulta TEXT NOT NULL,
            ip TEXT
        )
    """)

    for s in SIGNOS:
        cursor.execute("""
            INSERT INTO signos
            (nome, data_inicio, data_fim, elemento, planeta_regente, qualidade,
             descricao, caracteristicas, compatibilidade, cor, pedra, icone)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            s["nome"], s["data_inicio"], s["data_fim"], s["elemento"],
            s["planeta_regente"], s["qualidade"], s["descricao"],
            s["caracteristicas"], s["compatibilidade"], s["cor"],
            s["pedra"], s["icone"]
        ))

    conn.commit()
    total = cursor.execute("SELECT COUNT(*) FROM signos").fetchone()[0]
    conn.close()

    print(f"✅ Banco criado com sucesso: {DB_PATH}")
    print(f"   Total de signos inseridos: {total}")


if __name__ == "__main__":
    criar_banco()
