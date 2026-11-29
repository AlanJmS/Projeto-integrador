import sqlite3
from sqlite3 import Error

def conectar_bd():
    try:
        return sqlite3.connect("projeto_integrado.db")
    except Error as e:
        print(e)
    return None

### Criando a tabela de usuários

def criar_tabelas():
    try:
        conn = conectar_bd()
        sql_create_tables = """ CREATE TABLE IF NOT EXISTS usuario(
                                    id_usuario integer PRIMARY KEY AUTOINCREMENT,
                                    nome text NOT NULL,
                                    login text NOT NULL UNIQUE,
                                    senha text NOT NULL,
                                    perfil TEXT NOT NULL CHECK (perfil IN('aluno', 'professor', 'admin'))
                                );                   

                                CREATE TABLE IF NOT EXISTS admin (
                                    id_admin INTEGER PRIMARY KEY AUTOINCREMENT,
                                    nome TEXT NOT NULL,
                                    id_usuario INTEGER NOT NULL UNIQUE,

                                    FOREIGN KEY (id_usuario)
                                        REFERENCES usuario(id_usuario)
                                );

                                CREATE TABLE IF NOT EXISTS professor (
                                    id_professor INTEGER PRIMARY KEY AUTOINCREMENT,
                                    nome TEXT NOT NULL,
                                    id_usuario INTEGER NOT NULL UNIQUE,

                                    FOREIGN KEY (id_usuario)
                                        REFERENCES usuario(id_usuario)
                                );

                                CREATE TABLE IF NOT EXISTS aluno (
                                    id_aluno INTEGER PRIMARY KEY AUTOINCREMENT,
                                    nome TEXT NOT NULL,
                                    id_usuario INTEGER NOT NULL UNIQUE,

                                    FOREIGN KEY (id_usuario)
                                        REFERENCES usuario(id_usuario)
                                );

                                CREATE TABLE IF NOT EXISTS curso (
                                    id_curso INTEGER PRIMARY KEY AUTOINCREMENT,
                                    nome TEXT NOT NULL,
                                    descricao TEXT,
                                    carga_horaria INTEGER NOT NULL CHECK (carga_horaria > 0),
                                    dia_semana TEXT NOT NULL CHECK (dia_semana IN('segunda', 'terca', 'quarta', 'quinta', 'sexta')),
                                    horario TEXT NOT NULL CHECK (horario IN ('matutino', 'noturno')),
                                    id_professor INTEGER NOT NULL,

                                    FOREIGN KEY (id_professor)
                                        REFERENCES professor(id_professor)
                                );

                                CREATE TABLE IF NOT EXISTS matricula (
                                    id_matricula INTEGER PRIMARY KEY AUTOINCREMENT,
                                    id_aluno INTEGER NOT NULL,
                                    id_curso INTEGER NOT NULL,

                                    FOREIGN KEY (id_aluno) REFERENCES aluno(id_aluno),
                                    FOREIGN KEY (id_curso) REFERENCES curso(id_curso),
                                    UNIQUE (id_aluno, id_curso)
                                );

                                CREATE TABLE IF NOT EXISTS nota (
                                    id_notas INTEGER PRIMARY KEY AUTOINCREMENT,
                                    id_matricula INTEGER NOT NULL UNIQUE,
                                    nota1 REAL NULL CHECK (nota1 IS NULL OR nota1 BETWEEN 0 AND 10),
                                    nota2 REAL NULL CHECK (nota2 IS NULL OR nota2 BETWEEN 0 AND 10),
                                    nota3 REAL NULL CHECK (nota3 IS NULL OR nota3 BETWEEN 0 AND 10),
                                    trab_final REAL NULL CHECK (trab_final IS NULL OR trab_final BETWEEN 0 AND 10),

                                    FOREIGN KEY (id_matricula) REFERENCES matricula(id_matricula)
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