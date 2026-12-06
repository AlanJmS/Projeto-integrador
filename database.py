import sqlite3
from sqlite3 import Error

def conectar_bd():
    try:
        conn = sqlite3.connect("projeto_integrado.db")
        conn.execute("PRAGMA foreign_keys = ON")
        return conn
    except Error as e:
        print(e)
    return None

def autenticar_usuario(login, senha):
    conn = None
    try:
        conn = conectar_bd()
        cursor = conn.cursor()
        cursor.execute("SELECT id_usuario, nome, login, perfil FROM usuario WHERE login = ? and senha = ?", (login, senha))
        usuario = cursor.fetchone()
        return usuario
    except Error as e:
        print(e)
        return None
    finally:
        if conn:
            conn.close()

def listar_usuarios():
    conn = conectar_bd()
    cursor = conn.cursor()
    cursor.execute("SELECT id_usuario, nome, login, perfil FROM usuario")
    usuarios = cursor.fetchall()
    conn.close()
    return usuarios

def listar_cursos():
    conn = conectar_bd()
    cursor = conn.cursor()
    cursor.execute("SELECT id_curso, nome, descricao, dia, turno, carga_horaria, id_professor FROM curso")
    cursos = cursor.fetchall()
    conn.close()
    return cursos

def buscar_usuario(id_usuario):
    conn = None
    try:
        conn = conectar_bd()
        cursor = conn.cursor()
        cursor.execute("SELECT id_usuario, nome, login, perfil FROM usuario WHERE id_usuario = ?", (id_usuario,))
        usuario = cursor.fetchone()
        return usuario 
    except Error as e:
        print(e)
        return None
    finally:
        if conn:
            conn.close()

### Busca as informações de um curso específico
def buscar_curso(id_curso):
    conn = None
    try:
        conn = conectar_bd()
        cursor = conn.cursor()
        cursor.execute("SELECT id_curso, nome, descricao, dia, turno, carga_horaria, id_professor FROM curso WHERE id_curso = ?", (id_curso,))
        curso = cursor.fetchone()
        return curso
    except Error as e:
        print(e)
        return None
    finally:
        if conn:
            conn.close()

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
                                    nome TEXT NOT NULL UNIQUE,
                                    descricao TEXT,
                                    dia TEXT NOT NULL CHECK (dia IN ('segunda', 'terca', 'quarta', 'quinta', 'sexta')),
                                    turno TEXT NOT NULL CHECK (turno IN ('matutino', 'noturno')),
                                    carga_horaria INTEGER NOT NULL CHECK (carga_horaria > 0),
                                    id_professor INTEGER NOT NULL,

                                    FOREIGN KEY (id_professor) REFERENCES usuario(id_usuario)
                                );

                                CREATE TABLE IF NOT EXISTS matricula (
                                    id_matricula INTEGER PRIMARY KEY AUTOINCREMENT,
                                    id_aluno INTEGER NOT NULL,
                                    id_curso INTEGER NOT NULL,

                                    nota1 REAL CHECK (nota1 IS NULL OR nota1 BETWEEN 0 AND 10),
                                    nota2 REAL CHECK (nota2 IS NULL OR nota2 BETWEEN 0 AND 10),
                                    nota3 REAL CHECK (nota3 IS NULL OR nota3 BETWEEN 0 AND 10),
                                    trab_final REAL CHECK (trab_final IS NULL OR trab_final BETWEEN 0 AND 10),

                                    FOREIGN KEY (id_aluno) REFERENCES usuario(id_usuario) ON DELETE CASCADE,
                                    FOREIGN KEY (id_curso) REFERENCES curso(id_curso)     ON DELETE CASCADE,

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

### ADMIN

def cadastrar_usuario(nome, login, senha, perfil):
    try:
        conn = conectar_bd()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO usuario (nome, login, senha, perfil) VALUES (? ,? ,? ,?)", (nome, login, senha, perfil))
        conn.commit()
        return True
    except Exception:
        return False
    finally:
        conn.close()

def atualizar_usuario(id_usuario, nome, login, senha):
    conn = conectar_bd()
    cursor = conn.cursor()
    if senha == "":
        try:
            cursor.execute("UPDATE usuario SET nome = ?, login = ? WHERE id_usuario = ?", (nome, login, id_usuario))
            conn.commit()
            return True
        except Exception:
            return False
        finally:
            conn.close()
    else:
        try:
            cursor.execute("UPDATE usuario SET nome = ?, login = ?, senha = ? WHERE id_usuario = ?", (nome, login, senha, id_usuario))
            conn.commit()
            return True
        except Exception:
            return False
        finally:
            conn.close()

def cadastrar_curso(nome, descricao, dia, turno, carga_horaria, id_professor):
    conn = conectar_bd()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO curso (nome, descricao, dia, turno, carga_horaria, id_professor) VALUES (?, ?, ?, ?, ?, ?)", (nome, descricao, dia, turno, carga_horaria, id_professor))
        conn.commit()
        return True
    except Exception:
        return False
    finally:
        conn.close()

def atualizar_curso(id_curso, nome, descricao, dia, turno, carga_horaria, id_professor):
    conn = conectar_bd()
    cursor = conn.cursor()
    try:
        cursor.execute(
            """
            UPDATE curso
            SET nome = ?, descricao = ?, dia = ?, turno = ?, carga_horaria = ?, id_professor = ?
            WHERE id_curso = ?
            """, (nome, descricao, dia, turno, carga_horaria, id_professor, id_curso))
        conn.commit()
        return True
    except Exception:
        return False
    finally:
        conn.close()

def apagar_usuario(id_usuario):
    try:
        conn = conectar_bd()
        cursor = conn.cursor() 
        cursor.execute("DELETE FROM usuario WHERE id_usuario = ?", (id_usuario,))
        conn.commit()
        return True
    except Exception:
        return False
    finally:
        conn.close()

def apagar_curso(id_curso):
    conn = None
    try:
        conn = conectar_bd()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM curso WHERE id_curso = ?", (id_curso,))
        conn.commit()
        return True
    except Error as e:
        print(e)
        return False
    finally:
        if conn:
            conn.close()

def contar_alunos_curso(id_curso):
    conn = None
    try:
        conn = conectar_bd()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM matricula WHERE id_curso = ?", (id_curso,))
        return cursor.fetchone()
    except Error as e:
        print(e)
        return None
    finally:
        if conn:
            conn.close()

def contar_matriculas_aluno(id_aluno):
    conn = None
    try:
        conn = conectar_bd()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM matricula WHERE id_aluno = ?", (id_aluno,))
        return cursor.fetchone()
    except Error as e:
        print(e)
        return None
    finally:
        if conn:
            conn.close()

def contar_cursos_professor(id_professor):
    conn = None
    try:
        conn = conectar_bd()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM curso WHERE id_professor = ?", (id_professor,))
        return cursor.fetchone()
    except Error as e:
        print(e)
        return None
    finally:
        if conn:
            conn.close()

def listar_alunos_disponiveis(id_curso):
    conn = None
    try:
        conn = conectar_bd()
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT id_usuario, nome, login FROM usuario
            WHERE perfil = 'aluno'
              AND id_usuario NOT IN (SELECT id_aluno FROM matricula WHERE id_curso = ?)
            ORDER BY nome
            """, (id_curso,))
        return cursor.fetchall()
    except Error as e:
        print(e)
        return []
    finally:
        if conn:
            conn.close()

def matricular_aluno(id_aluno, id_curso):
    conn = None
    try:
        conn = conectar_bd()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO matricula (id_aluno, id_curso) VALUES (?, ?)", (id_aluno, id_curso))
        conn.commit()
        return True
    except Error as e:
        print(e)
        return False
    finally:
        if conn:
            conn.close()

### Busca as informações dos cursos onde esse professor é o responsável
def buscando_cursos_prof(id_professor):
    try:
        conn = conectar_bd()
        cursor = conn.cursor()
        cursor.execute("SELECT id_curso, nome, descricao, dia, turno, carga_horaria FROM curso WHERE id_professor = ?", (id_professor,))
        cursos = cursor.fetchall()
        return cursos
    except Error as e:
        print(e)
        return []
    finally:
        conn.close()

def buscando_alunos_por_curso(id_curso):
    conn = None

    try:
        conn = conectar_bd()
        cursor = conn.cursor()
        cursor.execute( ### Buscando os usuários do tipo aluno que estão matriculados no curso informado
                    """ SELECT u.id_usuario, u.nome, u.login, m.id_matricula, m.nota1, m.nota2, m.nota3, m.trab_final
                        FROM matricula m
                        JOIN usuario u
                            ON m.id_aluno = u.id_usuario
                        WHERE m.id_curso = ?
                        AND u.perfil = 'aluno'
                        ORDER BY u.nome
                    """, (id_curso,))
        alunos = cursor.fetchall()
        return alunos
    except Error as e:
        print(e)
        return []
    finally:
        if conn:
            conn.close()  


### Parte de aluno

def buscando_cursos_de_um_aluno(id_aluno):
    conn = None
    try:
        conn = conectar_bd()
        cursor = conn.cursor()
        cursor.execute(
                    """
                        SELECT c.id_curso, c.nome, c.descricao, c.dia, c.turno, c.carga_horaria, u.id_usuario
                        FROM matricula m
                        JOIN curso c
                        ON m.id_curso = c.id_curso
                        JOIN usuario u
                        ON c.id_professor = u.id_usuario
                        WHERE m.id_aluno = ?

                    """, (id_aluno,))
        cursos = cursor.fetchall()
        return cursos
    except Error as e:
        print(e)
        return []
    finally:
        if conn:
            conn.close()

def buscar_curso_do_aluno(id_aluno, id_curso):
    conn = None
    try:
        conn = conectar_bd()
        cursor = conn.cursor()
        cursor.execute(
                    """
                        SELECT c.id_curso, c.nome, c.descricao, c.carga_horaria, c.dia, c.turno, u.nome, m.nota1, m.nota2, m.nota3, m.trab_final
                        FROM matricula m
                        JOIN curso c
                        ON c.id_curso = m.id_curso
                        JOIN usuario u
                        ON c.id_professor = u.id_usuario
                        WHERE m.id_aluno = ? AND c.id_curso = ?
                    """, (id_aluno, id_curso))
        curso = cursor.fetchone()
        return curso
    except Error as e:
        print(e)
        return None
    finally:
        if conn:
            conn.close()

def editar_notas_do_aluno(id_aluno, id_curso, nota1, nota2, nota3, trab_final):
    conn = None
    try:
        conn = conectar_bd()
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE matricula
            SET nota1 = ?, nota2 = ?, nota3 = ?, trab_final = ?
            WHERE id_aluno = ? AND id_curso = ?
            """, (nota1, nota2, nota3, trab_final, id_aluno, id_curso))
        conn.commit()
        return True
    except Error as e:
        print(e)
        return False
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
                                ('Segurança da Informação', 'Conceitos de segurança digital, proteção de dados e boas práticas de segurança.', 60, 'sexta', 'noturno', 7),
                                ('Inglês Instrumental para Tecnologia', 'Vocabulário técnico e interpretação de textos em inglês voltados à tecnologia.', 40, 'segunda', 'matutino', 7),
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
                                ('Carlos Henrique', 'carlos@prof.com', 'senha123', 'professor'),
                                ('Mariana Alves', 'mariana@prof.com', 'senha123', 'professor'),
                                ('Rafael Costa', 'rafael@prof.com', 'senha123', 'professor'),
                                ('Juliana Martins', 'juliana@prof.com', 'senha123', 'professor'),
                                ('Felipe Rodrigues', 'felipe@prof.com', 'senha123', 'professor'),
                                ('Ana Beatriz', 'ana@prof.com', 'senha123', 'professor'),
                                ('Lucas Ferreira', 'lucas@prof.com', 'senha123', 'professor'),
                                ('Camila Oliveira', 'camila@prof.com', 'senha123', 'professor'),
                                ('Gabriel Santos', 'gabriel@prof.com', 'senha123', 'professor');
                        """)
        conn.commit()
    except Error as e:
        print(e)
    finally:
        if conn:
            conn.close()

### Populando a tabela de alunos

def criar_alunos():
    try:
        conn = conectar_bd()
        cursor = conn.cursor()
        cursor.executescript(
                        """ INSERT OR IGNORE INTO usuario (nome, login, senha, perfil) VALUES
                                ('Ana Beatriz Silva',          'ana.silva@aluno.com',          'senha123', 'aluno'),
                                ('Bruno Henrique Souza',       'bruno.souza@aluno.com',        'senha123', 'aluno'),
                                ('Carla Mendes Oliveira',      'carla.oliveira@aluno.com',     'senha123', 'aluno'),
                                ('Daniel Ferreira Lima',       'daniel.lima@aluno.com',        'senha123', 'aluno'),
                                ('Eduarda Santos Costa',       'eduarda.costa@aluno.com',      'senha123', 'aluno'),
                                ('Felipe Almeida Rocha',       'felipe.rocha@aluno.com',       'senha123', 'aluno'),
                                ('Gabriela Nunes Pereira',     'gabriela.pereira@aluno.com',   'senha123', 'aluno'),
                                ('Henrique Barbosa Alves',     'henrique.alves@aluno.com',     'senha123', 'aluno'),
                                ('Isabela Ribeiro Martins',    'isabela.martins@aluno.com',    'senha123', 'aluno'),
                                ('João Pedro Cardoso',         'joao.cardoso@aluno.com',       'senha123', 'aluno'),
                                ('Karina Lopes Araújo',        'karina.araujo@aluno.com',      'senha123', 'aluno'),
                                ('Leonardo Gomes Freitas',     'leonardo.freitas@aluno.com',   'senha123', 'aluno'),
                                ('Mariana Castro Dias',        'mariana.dias@aluno.com',       'senha123', 'aluno')
                        """)
        conn.commit()
    except Error as e:
        print(e)
    finally:
        if conn:
            conn.close()

def criar_matriculas():
    try:
        conn = conectar_bd()
        cursor = conn.cursor()

        cursor.executescript(
                         """
                            INSERT OR IGNORE INTO matricula
                            (id_aluno, id_curso, nota1, nota2, nota3, trab_final)
                            VALUES
                                ((SELECT id_usuario FROM usuario WHERE login = 'ana.silva@aluno.com'), 6, 8.0, 7.5, 9.0, 8.5),
                                ((SELECT id_usuario FROM usuario WHERE login = 'bruno.souza@aluno.com'), 6, 9.0, 8.5, NULL, NULL),
                                ((SELECT id_usuario FROM usuario WHERE login = 'carla.oliveira@aluno.com'), 5, 10, 9, 8.75, 4),
                                ((SELECT id_usuario FROM usuario WHERE login = 'carla.oliveira@aluno.com'), 3, 2, 1, 8.75, 4),
                                ((SELECT id_usuario FROM usuario WHERE login = 'carla.oliveira@aluno.com'), 6, 7.5, 4, 7.25, 8),
                                ((SELECT id_usuario FROM usuario WHERE login = 'carla.oliveira@aluno.com'), 7, 7.5, NULL, NULL, NULL),
                                ((SELECT id_usuario FROM usuario WHERE login = 'daniel.lima@aluno.com'), 6, NULL, NULL, NULL, NULL),
                                ((SELECT id_usuario FROM usuario WHERE login = 'eduarda.costa@aluno.com'), 6, 8.0, 9.0, 8.5, 9.0),
                                ((SELECT id_usuario FROM usuario WHERE login = 'felipe.rocha@aluno.com'), 6, NULL, 7.5, NULL, NULL),
                                ((SELECT id_usuario FROM usuario WHERE login = 'gabriela.pereira@aluno.com'), 6, 9.0, 9.5, 10.0, 9.0),
                                ((SELECT id_usuario FROM usuario WHERE login = 'henrique.alves@aluno.com'), 6, NULL, NULL, NULL, NULL),
                                ((SELECT id_usuario FROM usuario WHERE login = 'isabela.martins@aluno.com'), 6, 8.5, NULL, NULL, NULL),
                                ((SELECT id_usuario FROM usuario WHERE login = 'joao.cardoso@aluno.com'), 6, 6.5, 7.0, 7.5, 8.0),
                                ((SELECT id_usuario FROM usuario WHERE login = 'karina.araujo@aluno.com'), 6, NULL, NULL, NULL, NULL),
                                ((SELECT id_usuario FROM usuario WHERE login = 'leonardo.freitas@aluno.com'), 6, 9.0, 9.0, 8.0, 9.0),
                                ((SELECT id_usuario FROM usuario WHERE login = 'mariana.dias@aluno.com'), 6, NULL, 6.5, NULL, NULL);
                        """)
        conn.commit()
    except Error as e:
        print(e)
    finally:
        if conn:
            conn.close()

def criar_adm():
    conn = conectar_bd()
    cursor = conn.cursor()
    cursor.execute("INSERT OR IGNORE INTO usuario (nome, login, senha, perfil) VALUES ('admin', 'admin@admin.com', 'admin', 'admin')")