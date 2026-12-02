import sqlite3
from sqlite3 import Error

def conectar_bd():
    try:
        return sqlite3.connect("projeto_integrado.db")
        conn.execute("PRAGMA foreign_keys = ON;") 
    except Error as e:
        print(e)
    return None

### Criando a tabela de usuários

def autenticar_usuario(login, senha):
    conn = conectar_bd()
    cursor = conn.cursor()
    cursor.execute("SELECT id_usuario, nome, login, senha FROM usuario WHERE login = ? and senha = ?", (login, senha))
    usuario = cursor.fetchone()
    conn.close()
    return usuario

def criar_tabelas():
    try:
        conn = conectar_bd()
        sql_create_tables = """
                                CREATE TABLE IF NOT EXISTS usuario (
                                    id_usuario INTEGER PRIMARY KEY AUTOINCREMENT,
                                    nome TEXT NOT NULL,
                                    login TEXT NOT NULL UNIQUE,
                                    senha TEXT NOT NULL,
                                    perfil TEXT NOT NULL CHECK (perfil IN ('aluno', 'professor', 'admin'))
                                );

                                CREATE TABLE IF NOT EXISTS curso (
                                    id_curso INTEGER PRIMARY KEY AUTOINCREMENT,
                                    nome TEXT NOT NULL,
                                    descricao TEXT,
                                    dia TEXT NOT NULL CHECK (dia IN ('segunda', 'terca', 'quarta', 'quinta', 'sexta')),
                                    turno TEXT NOT NULL CHECK (turno IN ('matutino', 'noturno')),
                                    carga_horaria INTEGER NOT NULL CHECK (
                                        carga_horaria > 0
                                    ),
                                    id_professor INTEGER NOT NULL UNIQUE,

                                    FOREIGN KEY (id_professor)
                                        REFERENCES usuario(id_usuario)
                                );

                                CREATE TABLE IF NOT EXISTS matricula (
                                    id_matricula INTEGER PRIMARY KEY AUTOINCREMENT,
                                    id_aluno INTEGER NOT NULL,
                                    id_curso INTEGER NOT NULL,

                                    nota1 REAL CHECK (
                                        nota1 IS NULL OR nota1 BETWEEN 0 AND 10
                                    ),
                                    nota2 REAL CHECK (
                                        nota2 IS NULL OR nota2 BETWEEN 0 AND 10
                                    ),
                                    nota3 REAL CHECK (
                                        nota3 IS NULL OR nota3 BETWEEN 0 AND 10
                                    ),
                                    trab_final REAL CHECK (
                                        trab_final IS NULL OR trab_final BETWEEN 0 AND 10
                                    ),

                                    FOREIGN KEY (id_aluno)
                                        REFERENCES usuario(id_usuario),

                                    FOREIGN KEY (id_curso)
                                        REFERENCES curso(id_curso),

                                    UNIQUE (id_aluno, id_curso)
                                );
                            """
        cursor = conn.cursor()
        cursor.executescript(sql_create_tables)
        conn.commit()
    except Error as e:
        print(e)
    finally:
        if conn:
            conn.close()


### Populando a tabela de cursos com os cursos informados na documentação

def criar_cursos():
    try:
        conn = conectar_bd()
        cursor = conn.cursor()
        cursor.executescript(
            """ INSERT OR IGNORE INTO curso (nome, descricao, carga_horaria, dia, turno, id_professor) VALUES
                    ('Desenvolvimento Web', 'Criação de sites e aplicações web utilizando HTML, CSS e JavaScript.', 80, 'segunda', 'noturno', 1),

                    ('Programação em Python', 'Fundamentos da programação e desenvolvimento de aplicações utilizando Python.', 60, 'terca', 'noturno', 2),
                    ('Banco de Dados', 'Modelagem, criação e manipulação de bancos de dados relacionais utilizando SQL.', 60, 'quarta', 'noturno', 3),
                    ('Redes de Computadores', 'Fundamentos de redes, protocolos de comunicação e infraestrutura de redes.', 60, 'quinta', 'noturno', 4),
                    ('Segurança da Informação', 'Conceitos de segurança digital, proteção de dados e boas práticas de segurança.', 60, 'sexta', 'noturno', 5),
                    ('Inglês Instrumental para Tecnologia', 'Vocabulário técnico e interpretação de textos em inglês voltados à tecnologia.', 40, 'segunda', 'matutino', 6),
                    ('Produção de Conteúdo Digital', 'Criação e edição de conteúdos digitais para diferentes plataformas.', 40, 'terca', 'matutino', 7),
                    ('Desenvolvimento Mobile', 'Fundamentos da criação de aplicativos para dispositivos móveis.', 80, 'quarta', 'matutino', 8),
                    ('Inteligência Artificial para Negócios', 'Aplicações de inteligência artificial na automação e nas atividades empresariais.', 40, 'quinta', 'matutino', 9)
            """)
        conn.commit()
    except Error as e:
        print(e)
    finally:
        if conn:
            conn.close()



### Populando a tabela de professores

def criar_professores():
    try:
        conn = conectar_bd()
        cursor = conn.cursor()
        cursor.executescript(
            """ INSERT OR IGNORE INTO usuario (nome, login, senha, perfil) VALUES
                    ('Carlos Henrique', 'carlos.henrique', 'senha123', 'professor'),
                    ('Mariana Alves', 'mariana.alves', 'senha123', 'professor'),
                    ('Rafael Costa', 'rafael.costa', 'senha123', 'professor'),
                    ('Juliana Martins', 'juliana.martins', 'senha123', 'professor'),
                    ('Felipe Rodrigues', 'felipe.rodrigues', 'senha123', 'professor'),
                    ('Ana Beatriz', 'ana.beatriz', 'senha123', 'professor'),
                    ('Lucas Ferreira', 'lucas.ferreira', 'senha123', 'professor'),
                    ('Camila Oliveira', 'camila.oliveira', 'senha123', 'professor'),
                    ('Gabriel Santos', 'gabriel.santos', 'senha123', 'professor');
            """)
        conn.commit()
    except Error as e:
        print(e)
    finally:
        if conn:
            conn.close()

### Usuários de teste

def criar_usuarios_iniciais():
    try:
        conn = conectar_bd()
        cursor = conn.cursor()
        cursor.execute("INSERT OR IGNORE INTO usuario (id_usuario, login, senha, nome, perfil) VALUES (99, 'admin@admin.com','admin', 'adm', 'admin')")
        cursor.execute("INSERT OR IGNORE INTO usuario (id_usuario, login, senha, nome, perfil) VALUES (98, 'ol@prof.com','professor','professor_1', 'professor')")
        cursor.execute("INSERT OR IGNORE INTO usuario (id_usuario, login, senha, nome, perfil) VALUES (97, 'clovis@aluno.com','aluno', 'clovis', 'aluno')")
        conn.commit()
    except Error as e:
        print(e)
    finally:
        if conn:
            conn.close()

def criar_registros():
    criar_professores()
    criar_cursos()