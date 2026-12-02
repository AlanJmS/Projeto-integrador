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

class Administrador(Usuario):
    def __init__(self, id_usuario, nome, login, perfil):
        super().__init__(id_usuario, nome, login, perfil)

class Aluno(Usuario):
    def __init__(self, id_usuario, nome, login, perfil):
        super().__init__(id_usuario, nome, login, perfil)

class Professor(Usuario):
    def __init__(self, id_usuario, nome, login, perfil):
        super().__init__(id_usuario, nome, login, perfil)

class Curso:
    def __init__(self, id_curso, nome, descricao, dia, turno, carga_horaria, id_professor):
        self.id = id_curso
        self.nome = nome
        self.descricao = descricao
        self.dia = dia
        self.turno = turno
        self.carga_horaria = carga_horaria
        self.id_professor = id_professor