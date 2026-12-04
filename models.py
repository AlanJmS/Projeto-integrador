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
    def listar_cursos(id_usuario):
        cursos = db.buscando_cursos_prof(id_usuario)
        return [Curso(id_curso, nome, descricao, dia, turno, carga_horaria, id_usuario) for id_curso, nome, descricao, dia, turno, carga_horaria in cursos]
    @staticmethod   
    def buscar_alunos(id_curso):
        alunos = db.buscando_alunos_por_curso(id_curso)
        return alunos ### Retorna os dados em formato 'cru', devido a presença de dados de mais de uma tabela, o acesso deve ser por meio das posições desses dados, por exemplo: id_aluno = i[0]

class Curso:
    def __init__(self, id_curso, nome, descricao, dia, turno, carga_horaria, id_professor):
        self.id_curso = id_curso
        self.nome = nome
        self.descricao = descricao
        self.dia = dia
        self.turno = turno
        self.carga_horaria = carga_horaria
        self.id_professor = id_professor