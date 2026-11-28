# LearnHub — Plataforma de Resumos Acadêmicos

> Sistema web onde estudantes publicam resumos e documentos em PDF organizados por área. A página inicial recomenda conteúdos de acordo com os temas que cada usuário mais publica.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=flat&logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat&logo=sqlite&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=flat&logo=sqlalchemy&logoColor=white)

## Funcionalidades

- **Cadastro e login** com senhas protegidas por hash (bcrypt) e sessões do Flask.
- **Upload de resumos em PDF** (até 10 MB), com título, área, descrição e autor.
- **Áreas:** TI, Psicologia, Medicina, Jornalismo e Direito, cada uma com sua própria página.
- **Busca** de resumos por título.
- **Recomendação:** a página inicial identifica as três áreas em que o usuário mais publica e mostra os resumos mais recentes de outros autores nessas áreas.
- **Perfil** com foto e lista de resumos publicados.

## Destaques técnicos

- Consulta de recomendação feita com agregação no SQLAlchemy (`GROUP BY` e `COUNT`), em vez de carregar tudo na memória.
- Histórico de alterações do banco com **Flask-Migrate** (Alembic).
- Limite de upload aplicado pelo próprio Flask (`MAX_CONTENT_LENGTH`).
- Planejamento das telas e requisitos feito antes do código, com o trabalho organizado em um quadro no Trello.

## Como executar

```bash
pip install -r requirements.txt
cd lib/controller
python -c "from app import app, db; app.app_context().push(); db.create_all()"   # cria o banco SQLite
python app.py                                                                     # http://127.0.0.1:5000/login
```

## Estrutura

```
lib/
├── config/models.py        # modelos Usuario e Resumo (SQLAlchemy)
└── controller/
    ├── app.py              # rotas Flask
    ├── templates/          # telas (login, cadastro, principal, áreas, envio, perfil)
    └── static/             # CSS e uploads
migrations/                 # histórico do banco (Alembic)
```

---

## 🇺🇸 English

**LearnHub is a web platform where students publish their study notes and PDF documents, organized by subject area.** It is built with Python, Flask, SQLAlchemy and SQLite. It includes registration and login with bcrypt-hashed passwords, PDF uploads of up to 10 MB, search by title, and a simple recommendation feed: the home page finds the three subjects a user publishes in most and shows the newest notes from other authors in those subjects. Database schema changes are versioned with Flask-Migrate (Alembic).

---

Desenvolvido por **[Amanda Bonfim](https://github.com/amandabonfim05)**
