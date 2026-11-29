from flask import Flask
from database import *
from models import Usuario, Administrador, Aluno, Professor


if __name__ == '__main__':
    criar_tabelas()