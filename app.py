from flask import Flask, render_template, request, redirect, url_for, session
from database import criar_tabelas
from models import *

app = Flask(__name__)

app.secret_key = 'chave_secreta_queremos_férias'

@app.route('/')
def index():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':
        email = request.form['email']
        senha = request.form['senha']
        usuario = Usuario.autenticar(email, senha)

        if usuario:
            session['id_usuario'] = usuario.id
            session['nome'] = usuario.nome
            session['perfil'] = usuario.perfil
            return redirect(url_for('inicio'))

        else:
            return render_template('login.html', erro='Login ou senha incorretos!')
    return render_template('login.html')

@app.route('/inicio')
def inicio():

    if 'id_usuario' not in session:
        return redirect(url_for('login'))

    return render_template('inicio.html', nome=session['nome'], perfil=session['perfil'])

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':

    criar_tabelas()

    app.run(debug=True)