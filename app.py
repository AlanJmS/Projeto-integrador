from flask import Flask, render_template, request, redirect, url_for, session
from database import *
from models import Usuario, Administrador, Aluno, Professor


app = Flask(__name__)
app.secret_key = 'chave_nem_tão_secreta_assim'


@app.route('/', methods=['GET', 'POST'])
def login():
    erro = None

    if request.method == 'POST':
        login_form = request.form.get('login')
        senha = request.form.get('senha')
        usuario = Usuario.autenticar(login_form, senha)

        if usuario:
            session['id_usuario'] = usuario.id_usuario
            session['nome_usuario'] = usuario.nome
            session['login_usuario'] = usuario.login
            session['perfil_usuario'] = usuario.perfil

            if usuario.perfil == 'admin':
                return redirect(url_for('tela_admin'))
            elif usuario.perfil == 'professor':
                return redirect(url_for('tela_professor'))
            elif usuario.perfil == 'aluno':
                return redirect(url_for('tela_aluno'))
            else:
                erro = 'Perfil de usuário não reconhecido.'
        else:
            erro = 'Login ou senha incorretos, entre em contato com a administração!'

    return render_template('login.html', erro=erro)


@app.route('/tela_admin', methods=['GET', 'POST'])
def tela_admin():
    if session.get('perfil_usuario') != 'admin' : return redirect(url_for('login'))

    return render_template('tela_inicial_admin.html')

@app.route('/tela_aluno', methods=['GET', 'POST'])
def tela_aluno():
    if session.get('perfil_usuario') != 'aluno' : return redirect(url_for('login'))

    return render_template('tela_inicial_aluno.html')

@app.route('/tela_professor', methods=['GET', 'POST'])
def tela_professor():
    if session.get('perfil_usuario') != 'professor' : return redirect(url_for('login'))
    cursos = Professor.listar_cursos(session.get('id_usuario'))
    nome = session.get('nome_usuario')
    return render_template('tela_inicial_professor.html', cursos = cursos, nome = nome)

@app.route('/ver_curso', methods=['POST'])
def ver_curso():
    if session.get('perfil_usuario') != 'professor' : return redirect(url_for('login'))
    nome = session.get('nome_usuario')
    id_curso = request.form.get('id_curso')

    if id_curso is None: return redirect(url_for('tela_professor'))

    curso = Professor.buscar_curso(id_curso)

    if curso.id_professor != session.get('id_usuario'): return "Você não tem permissão para acessar este curso.", 403

    alunos = Professor.buscar_alunos(id_curso)

    return render_template('tela_detalhes_curso.html', curso = curso, alunos = alunos, nome = nome)




if __name__ == '__main__':
    criar_tabelas()
    criar_professores()
    criar_alunos()
    criar_cursos()
    criar_matriculas()
    criar_usuarios_iniciais()
    app.run(debug=True)