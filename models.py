import database as db

class Usuario:
    def __init__(self, id_usuario, nome, email, perfil, senha):
        self.id = id_usuario
        self.nome = nome
        self.email = email
        self.perfil = perfil
        self.senha = senha

    @staticmethod
    def autenticar(email, senha):
        dados = db.autenticar_usuario(email, senha)
        if dados:
            id_u, nome, email, perfil, senha = dados
            if perfil == 'admin':
                return Administrador(id_u, nome, email, perfil)
            if perfil == 'Aluno':
                return Aluno(id_u, nome, email, perfil)
            if perfil == 'Professor':
                return Professor(id_u, nome, email, perfil)
        return None

class Administrador(Usuario):
    def __init__(self, id_usuario, nome, email, perfil):
        super().__init__(id_usuario, nome, email, perfil, None)

class Aluno(Usuario):
    def __init__(self, id_usuario, nome, email, perfil):
        super().__init__(id_usuario, nome, email, perfil, None)

def fazer_login(email, senha):
    return db.autenticar_usuario(email, senha)

def visualizar_cursos_matriculados(id_aluno):
    return db.obter_cursos_matriculados(id_aluno)

def consultar_notas(id_matricula):
    return db.obter_notas(id_matricula)


def visualizar_media_e_situacao(id_matricula):
    return db.obter_media_e_situacao(id_matricula)

def consultar_informacoes_curso_e_professor(id_curso):
    return db.obter_informacoes_curso_e_professor(id_curso)

class Professor(Usuario):
    def __init__(self, id_usuario, nome, email, perfil):
        super().__init__(id_usuario, nome, email, perfil, None)

class Curso:
    def __init__(self, id_curso, nome, descricao):
        self.id = id_curso
        self.nome = nome
        self.descricao = descricao