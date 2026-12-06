import database as db

class Usuario:
    def __init__(self, id_usuario, nome, login, perfil):
        self.id_usuario = id_usuario
        self.nome = nome
        self.login = login
        self.perfil = perfil

    @staticmethod
    def autenticar(login, senha):
        dados = db.autenticar_usuario(login, senha)
        if dados:
            id_usuario, nome, login, perfil = dados
            if perfil == 'admin':
                return Administrador(id_usuario, nome, login, perfil)
            if perfil == 'aluno':
                return Aluno(id_usuario, nome, login, perfil)
            if perfil == 'professor':
                return Professor(id_usuario, nome, login, perfil)
        return None
    
    @staticmethod
    def buscar_usuario(id_usuario):
        usuario = db.buscar_usuario(id_usuario)
        if usuario:
            id_u, nome, login, perfil = usuario
            if perfil == 'professor': return Professor(id_u, nome, login, perfil)
            elif perfil == 'aluno': return Aluno(id_u, nome, login, perfil)
        return None
    
    @staticmethod
    def buscar_curso(id_curso):
        curso = db.buscar_curso(id_curso)
        if curso:
            id_curso, nome, descricao, dia, turno, carga_horaria, id_professor = curso
            return Curso(id_curso, nome, descricao, dia, turno, carga_horaria, id_professor)
        return None



class Administrador(Usuario):
    def __init__(self, id_usuario, nome, login, perfil):
        super().__init__(id_usuario, nome, login, perfil)
    def listar_usuarios():
        usuarios = db.listar_usuarios()
        return [Usuario(id_u, nome, login, perfil) for id_u, nome, login, perfil in usuarios]
    def listar_cursos():
        cursos = db.listar_cursos()
        return [Curso(id_curso, nome, descricao, dia, turno, carga_horaria, id_professor) for id_curso, nome, descricao, dia, turno, carga_horaria, id_professor in cursos]
    @staticmethod
    def cadastrar_usuario(nome, login, senha, perfil):
        return db.cadastrar_usuario(nome, login, senha, perfil)
    @staticmethod
    def atualizar_usuario(id_usuario, nome, login, senha):
        return db.atualizar_usuario(id_usuario, nome, login, senha)
    @staticmethod
    def apagar_usuario(id_usuario):
        return db.apagar_usuario(id_usuario)
    @staticmethod
    def cadastrar_curso( nome, descricao, dia, turno, carga_horaria, id_professor):
        return db.cadastrar_curso(nome, descricao, dia, turno, carga_horaria, id_professor)
    @staticmethod
    def atualizar_curso(id_curso, nome, descricao, dia, turno, carga_horaria, id_professor):
        return db.atualizar_curso(id_curso, nome, descricao, dia, turno, carga_horaria, id_professor)
    @staticmethod
    def apagar_curso(id_curso):
        return db.apagar_curso(id_curso)
    @staticmethod
    def listar_alunos_disponiveis(id_curso):
        alunos = db.listar_alunos_disponiveis(id_curso)
        return [Aluno(id_u, nome, login, 'aluno') for id_u, nome, login in alunos]
    @staticmethod
    def matricular_aluno(id_aluno, id_curso):
        return db.matricular_aluno(id_aluno, id_curso)
    @staticmethod
    def contar_matriculas_aluno(id_aluno):
        return db.contar_matriculas_aluno(id_aluno)
    @staticmethod
    def contar_alunos_curso(id_curso):
        return db.contar_alunos_curso(id_curso)
    @staticmethod
    def contar_cursos_professor(id_professor):
        return db.contar_cursos_professor(id_professor)
    
class Aluno(Usuario):
    def __init__(self, id_usuario, nome, login, perfil):
        super().__init__(id_usuario, nome, login, perfil)

    @staticmethod
    def buscar_cursos_aluno(id_usuario):
        cursos = db.buscando_cursos_de_um_aluno(id_usuario)
        return [Curso(id_curso, nome, descricao, dia, turno, carga_horaria, id_usuario) for id_curso, nome, descricao, dia, turno, carga_horaria, id_usuario in cursos]
    @staticmethod
    def buscar_detalhes_do_curso(id_aluno, id_curso):
        detalhes_curso=  db.buscar_curso_do_aluno(id_aluno, id_curso)
        return detalhes_curso


class Professor(Usuario):
    def __init__(self, id_usuario, nome, login, perfil):
        super().__init__(id_usuario, nome, login, perfil)
    @staticmethod
    def listar_curso_professor(id_usuario):
        cursos = db.buscando_cursos_prof(id_usuario)
        return [Curso(id_curso, nome, descricao, dia, turno, carga_horaria, id_usuario) for id_curso, nome, descricao, dia, turno, carga_horaria in cursos]
    @staticmethod   
    def buscar_alunos(id_curso):
        alunos = db.buscando_alunos_por_curso(id_curso)
        return alunos ### Retorna os dados em formato 'cru', devido a presença de dados de mais de uma tabela, o acesso deve ser por meio das posições desses dados, por exemplo: id_aluno = i[0]

    @staticmethod
    def editar_notas(id_aluno, id_curso, nota1, nota2, nota3, trab_final):
        return db.editar_notas_do_aluno(id_aluno, id_curso, nota1, nota2, nota3, trab_final)
class Curso:
    def __init__(self, id_curso, nome, descricao, dia, turno, carga_horaria, id_professor):
        self.id_curso = id_curso
        self.nome = nome
        self.descricao = descricao
        self.dia = dia
        self.turno = turno
        self.carga_horaria = carga_horaria
        self.id_professor = id_professor