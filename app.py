from flask import Flask, render_template, request, redirect, url_for, session
from database import *
from models import Usuario, Administrador, Aluno, Professor
from calc_notas import calcular_situacao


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

    usuarios = Administrador.listar_usuarios()
    cursos = Administrador.listar_cursos()
    aba = request.args.get('aba', 'usuarios')

    return render_template('tela_inicial_admin.html', aba=aba, usuarios=usuarios, cursos = cursos, id=session.get('id_usuario'), nome=session.get('nome_usuario'), login=session.get('login_usuario'), perfil=session.get('perfil_usuario'))

@app.route('/gerenciar_usuario', methods=['GET', 'POST'])
def gerenciar_usuario():
    if session.get('perfil_usuario') != 'admin': return redirect(url_for('login'))

    if request.method == 'POST':
        acao = request.form.get('acao')
        id_usuario = request.form.get('id_usuario')

        if acao == "novo_usuario":    
            return render_template('tela_gerenciar_usuario_admin.html', usuario=None)

        elif acao == "buscar_usuario": 
            usuario = Usuario.buscar_usuario(id_usuario)
            if usuario:
                return render_template('tela_gerenciar_usuario_admin.html', usuario=usuario)

        elif acao == "salvar_usuario": 
            nome, login, senha = request.form.get('nome'), request.form.get('login'), request.form.get('senha')
            if id_usuario:
                sucesso = Administrador.atualizar_usuario(id_usuario, nome, login, senha)
            else:
                sucesso = Administrador.cadastrar_usuario(nome, login, senha, request.form.get('perfil'))
            if sucesso:
                return redirect(url_for('tela_admin'))
            return render_template('tela_gerenciar_usuario_admin.html', usuario=request.form, erro="Não foi possível salvar. Verifique se esse login já está em uso.")

    return redirect(url_for('tela_admin'))

@app.route('/gerenciar_curso', methods=['GET', 'POST'])
def gerenciar_curso():
    if session.get('perfil_usuario') != 'admin': return redirect(url_for('login'))

    if request.method == 'POST':
        acao = request.form.get('acao')
        id_curso = request.form.get('id_curso')
        professores = [u for u in Administrador.listar_usuarios() if u.perfil == 'professor']

        if acao == "novo_curso":
            return render_template('tela_gerenciar_curso_admin.html', curso=None, professores=professores)

        elif acao == "buscar_curso":
            curso = Usuario.buscar_curso(id_curso)
            if curso:
                return render_template('tela_gerenciar_curso_admin.html', curso=curso, professores=professores)

        elif acao == "editar_curso":
            nome, descricao = request.form.get('nome'), request.form.get('descricao')
            dia, turno = request.form.get('dia'), request.form.get('turno')
            carga_horaria, id_professor = request.form.get('carga_horaria'), request.form.get('id_professor')

            if id_curso: ### Se o id_curso está preenchido, atualiza. Se não, cria.
                sucesso = Administrador.atualizar_curso(id_curso, nome, descricao, dia, turno, carga_horaria, id_professor)
            else:
                sucesso = Administrador.cadastrar_curso(nome, descricao, dia, turno, carga_horaria, id_professor)

            if sucesso:
                return redirect(url_for('tela_admin', aba='cursos'))
            return render_template('tela_gerenciar_curso_admin.html', curso=request.form, professores=professores,
                                   erro="Não foi possível salvar. Verifique se já existe um curso com esse nome.")

    return redirect(url_for('tela_admin', aba='cursos'))

@app.route('/confirmar_exclusao_curso', methods=['GET', 'POST'])
def confirmar_exclusao_curso():
    if session.get('perfil_usuario') != 'admin': return redirect(url_for('login'))

    if request.method == 'POST':
        Administrador.apagar_curso(request.form['id_curso'])
        return redirect(url_for('tela_admin', aba='cursos'))

    id_curso = request.args.get('id_curso')
    curso = Usuario.buscar_curso(id_curso)
    if not curso: return redirect(url_for('tela_admin'))

    qtd_alunos = Administrador.contar_alunos_curso(id_curso)
    return render_template('tela_exclusao_curso_admin.html', curso=curso, qtd_alunos=qtd_alunos)

@app.route('/confirmar_exclusao_usuario', methods=['GET', 'POST'])
def confirmar_exclusao_usuario():
    if session.get('perfil_usuario') != 'admin': return redirect(url_for('login'))

    if request.method == 'POST':
        Administrador.apagar_usuario(request.form['id_usuario'])
        return redirect(url_for('tela_admin'))

    id_usuario = request.args.get('id_usuario')
    usuario = Usuario.buscar_usuario(id_usuario)   # só devolve professor ou aluno
    if not usuario: return redirect(url_for('tela_admin'))

    if usuario.perfil == 'professor':
        qtd = Administrador.contar_cursos_professor(id_usuario)
    else:
        qtd = Administrador.contar_matriculas_aluno(id_usuario)

    return render_template('tela_exclusao_usuario_admin.html', usuario=usuario, qtd=qtd)

@app.route('/matricular_aluno', methods=['GET', 'POST'])
def matricular_aluno():
    if session.get('perfil_usuario') != 'admin': return redirect(url_for('login'))

    if request.method == 'POST':
        acao = request.form.get('acao')
        id_curso = request.form.get('id_curso')
        curso = Usuario.buscar_curso(id_curso)

        if curso:
            if acao == "abrir_matricula":
                alunos = Administrador.listar_alunos_disponiveis(id_curso)
                return render_template('tela_criar_matricula_admin.html', curso=curso, alunos=alunos)

            elif acao == "salvar_matricula":
                if Administrador.matricular_aluno(request.form.get('id_aluno'), id_curso):
                    return redirect(url_for('tela_admin', aba='cursos'))
                alunos = Administrador.listar_alunos_disponiveis(id_curso)
                return render_template('tela_criar_matricula_admin.html', curso=curso, alunos=alunos, erro="Não foi possível matricular o aluno.")

    return redirect(url_for('tela_admin', aba='cursos'))

@app.route('/tela_aluno', methods=['GET'])
def tela_aluno():
    if session.get('perfil_usuario') != 'aluno' : return redirect(url_for('login'))
    id_aluno = session.get('id_usuario')
    cursos = Aluno.buscar_cursos_aluno(id_aluno)

    cursos_com_professores = []
    for curso in cursos:
        professor = Usuario.buscar_usuario(curso.id_professor)
        if professor:
            curso.nome_professor = professor.nome
        else:
            curso.nome_professor = "Professor não encontrado"
        cursos_com_professores.append(curso)

    return render_template('tela_inicial_aluno.html', cursos = cursos_com_professores)

@app.route('/ver_situacao_academica', methods=['GET', 'POST'])
def tela_situacao_academica():
    if session.get('perfil_usuario') != 'aluno': return redirect(url_for('login'))
    id_aluno = session.get('id_usuario')
    if request.method == 'POST':
        id_curso = request.form.get('id_curso')
    curso = Aluno.buscar_detalhes_do_curso(id_aluno, id_curso)
    media_final, situacao = calcular_situacao(curso[7], curso[8], curso[9], curso[10])

    if not curso: return redirect(url_for('tela_aluno'))

    return render_template('tela_situacao_academica_aluno.html', curso=curso, media_final = media_final, situacao = situacao)

@app.route('/tela_professor', methods=['GET'])
def tela_professor():
    if session.get('perfil_usuario') != 'professor' : return redirect(url_for('login'))
    cursos = Professor.listar_curso_professor(session.get('id_usuario'))
    return render_template('tela_inicial_professor.html', cursos = cursos)

@app.route('/ver_curso', methods=['GET','POST'])
def ver_curso():
    if session.get('perfil_usuario') != 'professor' : return redirect(url_for('login'))
    id_curso = request.values.get('id_curso')
    if id_curso is None: return redirect(url_for('tela_professor'))

    curso = Professor.buscar_curso(id_curso)

    if curso.id_professor != session.get('id_usuario'): return render_template('tela_detalhes_curso_professor.html', erro = "Você não tem permissão para acessar este curso.")
    
    alunos = Professor.buscar_alunos(id_curso)
    alunos = [list(aluno) for aluno in alunos] ### Convertendo os alunos da query para uma lista

    for aluno in alunos:
        media, situacao = calcular_situacao(aluno[4], aluno[5], aluno[6], aluno[7])
        aluno.extend([media, situacao])

    return render_template('tela_detalhes_curso_professor.html', curso = curso, alunos = alunos)

@app.route('/editar_nota', methods=['GET', 'POST'])
def editar_notas():
    if session.get('perfil_usuario') != 'professor' : return redirect(url_for('login'))

    if request.method == "POST":
        id_aluno = request.form.get('id_aluno')
        id_curso = request.form.get('id_curso')
        nota1 = request.form.get('nota1') or None
        nota2 = request.form.get('nota2') or None
        nota3 = request.form.get('nota3') or None
        trab_final = request.form.get('trab_final') or None
        Professor.editar_notas(id_aluno,id_curso, nota1, nota2, nota3, trab_final)
        return redirect(url_for('ver_curso', id_curso = id_curso))

    id_aluno = request.args.get('id_aluno')
    id_curso = request.args.get('id_curso')
    dados = buscar_curso_do_aluno(id_aluno, id_curso)
    if not dados: return redirect(url_for('tela_professor'))

    return render_template('tela_editar_nota_professor.html', dados=dados, id_aluno=id_aluno, id_curso=id_curso)

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    criar_tabelas()
    criar_professores()
    criar_alunos()
    criar_cursos()
    criar_matriculas()
    criar_adm()
    app.run(debug=True)