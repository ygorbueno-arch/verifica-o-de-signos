# Descubra seu Signo Zodiacal (Python + SQLite)

Aplicação web em **Flask** que identifica o signo zodiacal a partir da data de nascimento e **salva todas as consultas** no banco SQLite.

## Tecnologias

- **Python 3.10+**
- **Flask**
- **SQLite**
- **Bootstrap 5** (CDN)
- **CSS próprio**

## Estrutura do projeto

```
zodiacos_python/
├── app.py                 → Aplicação principal Flask
├── criar_banco.py         → Script para criar e popular o SQLite
├── signos.db              → Banco SQLite (signos + consultas)
├── requirements.txt
├── static/
│   └── style.css
└── templates/
    ├── index.html         → Formulário de data
    ├── resultado.html     → Informações do signo
    └── historico.html     → Histórico de consultas
```

## Como rodar

```bash
pip install -r requirements.txt
python app.py
```

Acesse: **http://127.0.0.1:5000**

## Funcionalidades

### Consulta de signo
- Formulário com data de nascimento
- Resultado completo (elemento, planeta, características, compatibilidade, etc.)
- Tema de cor dinâmico conforme o elemento

### Registro de consultas
Toda vez que um usuário consulta um signo, é salvo no banco:
- Data de nascimento informada
- Signo encontrado
- Data/hora da consulta
- IP do usuário

### Página de histórico (`/historico`)
- Lista das últimas 100 consultas
- Estatísticas: quantas vezes cada signo foi consultado
- Total de consultas registradas

## Tabelas do banco

### `signos`
Dados dos 12 signos zodiacais.

### `consultas`
| Coluna            | Tipo    | Descrição                    |
|-------------------|---------|------------------------------|
| id                | INTEGER | Chave primária               |
| data_nascimento   | TEXT    | Data informada pelo usuário  |
| signo             | TEXT    | Signo descoberto             |
| data_consulta     | TEXT    | Data/hora da consulta        |
| ip                | TEXT    | IP do usuário                |

## Rotas

| Rota          | Descrição                          |
|---------------|------------------------------------|
| `/`           | Formulário de consulta             |
| `/resultado`  | Resultado do signo (salva no BD)   |
| `/historico`  | Histórico e estatísticas           |
