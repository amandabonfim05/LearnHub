
from flask import Flask, redirect, request, jsonify, render_template, session, url_for, flash
from flask_cors import CORS
from flask_migrate import Migrate
from sqlalchemy import func
import bcrypt
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'config')))
from models import db, Usuario, Resumo

app = Flask(__name__, static_folder=os.path.join(os.path.dirname(__file__), 'static'))
app.secret_key = os.environ.get('SECRET_KEY', 'dev-only-troque-em-producao')  # usado pelas sessões e pelo flash

app.config['MAX_CONTENT_LENGTH'] = 10 * 1024 * 1024  
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

CORS(app)
db.init_app(app)
migrate = Migrate(app, db)
with app.app_context():
    db.create_all()

@app.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    if request.method == 'POST':
        nome = request.form['nome']
        email = request.form['email']
        senha = request.form['senha']

        if Usuario.query.filter_by(email=email).first():
            flash('E-mail já cadastrado.', 'error')
            return render_template('Cadastro.html')

        senha_hash = bcrypt.hashpw(senha.encode('utf-8'), bcrypt.gensalt())
        novo_usuario = Usuario(nome=nome, email=email, senha_hash=senha_hash)
        db.session.add(novo_usuario)
        db.session.commit()

        flash('Cadastro realizado com sucesso. Faça login.', 'success')
        return redirect(url_for('login'))

    return render_template('Cadastro.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        senha = request.form['senha']

        usuario = Usuario.query.filter_by(email=email).first()
        if usuario and bcrypt.checkpw(senha.encode('utf-8'), usuario.senha_hash):
            session['usuario_id'] = usuario.id
            return redirect(url_for('perfil'))
        else:
            flash('Credenciais inválidas', 'error')
            return render_template('Login.html')

    return render_template('Login.html')


@app.route('/enviar_resumo_arquivo', methods=['POST'])
def enviar_resumo_arquivo():
    titulo = request.form['titulo']
    tema = request.form['tema']
    conteudo = request.form['conteudo']
    arquivo = request.files['arquivo']

    if not arquivo or not arquivo.filename.endswith('.pdf'):
        return "Apenas arquivos PDF são permitidos", 400

    if len(arquivo.read()) > 10 * 1024 * 1024:
        return "Arquivo excede o tamanho máximo de 10MB", 400
    arquivo.seek(0)

    upload_dir = os.path.join(app.static_folder, 'uploads')
    os.makedirs(upload_dir, exist_ok=True)
    caminho = os.path.join(upload_dir, arquivo.filename)
    arquivo.save(caminho)

    usuario_id = session.get('usuario_id')
    if not usuario_id:
        return "Usuário não está logado.", 401

    novo_resumo = Resumo(
    titulo=titulo,
    conteudo=conteudo,
    categoria=tema,
    usuario_id=usuario_id,
    arquivo=url_for('static', filename=f'uploads/{arquivo.filename}')
)

    db.session.add(novo_resumo)
    db.session.commit()

    return redirect(url_for('enviar_resumo_pagina'))

@app.route('/upload_foto', methods=['POST'])
def upload_foto():
    usuario_id = session.get('usuario_id')
    if not usuario_id:
        return redirect(url_for('login'))

    usuario = Usuario.query.get(usuario_id)
    foto = request.files['foto']

    if foto and foto.filename != '':
        nome_arquivo = f"usuario_{usuario_id}_{foto.filename}"

        upload_dir = os.path.join(app.static_folder, 'uploads')
        os.makedirs(upload_dir, exist_ok=True)
        caminho = os.path.join(upload_dir, nome_arquivo)

        foto.save(caminho)

        usuario.foto = url_for('static', filename=f'uploads/{nome_arquivo}')
        db.session.commit()

    return redirect(url_for('perfil'))

@app.route('/buscar_resumos_por_titulo')
def buscar_resumos_por_titulo():
    termo = request.args.get('q', '')
    resumos = Resumo.query.filter(Resumo.titulo.ilike(f"%{termo}%")).all()
    return jsonify([{
        'titulo': r.titulo,
        'conteudo': r.conteudo,
        'arquivo': r.arquivo,
        'categoria': r.categoria
    } for r in resumos])

@app.route('/resumos/<categoria>', methods=['GET'])
def listar_resumos_categoria(categoria):
    resumos = Resumo.query.filter_by(categoria=categoria).all()
    return jsonify([{
    'titulo': r.titulo,
    'conteudo': r.conteudo,
    'usuario_id': r.usuario_id,
    'arquivo': r.arquivo,
    'categoria': r.categoria
} for r in resumos])

@app.route('/perfil')
def perfil():
    usuario_id = session.get('usuario_id')
    if not usuario_id:
        return redirect(url_for('login'))

    usuario = Usuario.query.get(usuario_id)
    quantidade_resumos = Resumo.query.filter_by(usuario_id=usuario_id).count()

    return render_template('Perfil.html', usuario=usuario, quantidade_resumos=quantidade_resumos)

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

from sqlalchemy import func

@app.route('/principal')
def principal():
    if 'usuario_id' not in session:
        return redirect(url_for('login'))

    usuario_id = session['usuario_id']

    # Buscar os 3 temas que o usuário mais publica
    temas_mais_usados = (
        db.session.query(Resumo.categoria, func.count(Resumo.id).label('total'))
        .filter(Resumo.usuario_id == usuario_id)
        .group_by(Resumo.categoria)
        .order_by(func.count(Resumo.id).desc())
        .limit(3)
        .all()
    )

    categorias = [tema for tema, _ in temas_mais_usados]

    # Buscar resumos recomendados excluindo os do próprio usuário
    resumos_recomendados = (
        db.session.query(Resumo, Usuario)
        .join(Usuario, Resumo.usuario_id == Usuario.id)
        .filter(Resumo.categoria.in_(categorias), Resumo.usuario_id != usuario_id)
        .order_by(Resumo.data_criacao.desc())
        .limit(10)
        .all()
    )
    icones = {
    'ti': 'Computer',
    'psicologia': 'Neurology',
    'medicina': 'medical_services',
    'jornalismo': 'Newsmode',
    'direito': 'gavel'
}

    return render_template('Principal.html', resumos=resumos_recomendados, icones_por_categoria=icones)


@app.route('/pesquisar')
def pesquisar():
    return render_template('Pesquisar.html')

@app.route('/enviar')
def enviar_resumo_pagina():
    return render_template('Enviar.html')

@app.route('/ti')
def ti():
    if 'usuario_id' not in session:
        return redirect(url_for('login'))

    resumos = Resumo.query.filter_by(categoria='ti').all()
    return render_template('Ti.html', resumos=resumos, categoria='Ti')

@app.route('/psicologia')
def psicologia():
    if 'usuario_id' not in session:
        return redirect(url_for('login'))

    resumos = Resumo.query.filter_by(categoria='psicologia').all()
    return render_template('Psicologia.html', resumos=resumos, categoria='Psicologia')

@app.route('/medicina')
def medicina():
    if 'usuario_id' not in session:
        return redirect(url_for('login'))

    resumos = Resumo.query.filter_by(categoria='medicina').all()
    return render_template('Medicina.html', resumos=resumos, categoria='Medicina')

@app.route('/jornalismo')
def jornalismo():
    if 'usuario_id' not in session:
        return redirect(url_for('login'))

    resumos = Resumo.query.filter_by(categoria='jornalismo').all()
    return render_template('Jornalismo.html', resumos=resumos, categoria='Jornalismo')

@app.route('/direito')
def direito():
    if 'usuario_id' not in session:
        return redirect(url_for('login'))

    resumos = Resumo.query.filter_by(categoria='direito').all()
    return render_template('Direito.html', resumos=resumos, categoria='Direito')

@app.route('/')
def home():
    return 'Backend está rodando!'

if __name__ == '__main__':
    app.run(debug=True)
