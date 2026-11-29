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

class Professor(Usuario):
    def __init__(self, id_usuario, nome, email, perfil):
        super().__init__(id_usuario, nome, email, perfil, None)

class Curso:
    def __init__(self, id_curso, nome, descricao):
        self.id = id_curso
        self.nome = nome
        self.descricao = descricao