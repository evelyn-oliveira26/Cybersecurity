"""Verifica o login com dados fictícios e um banco temporário."""

import os
from pathlib import Path
import sqlite3
import tempfile
import unittest

from agent import app


class TestLogin(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.senha = "Senha-ficticia-para-teste"
        cls.hash_senha = app.gerar_hash_senha(cls.senha)

    def setUp(self):
        self.diretorio_original = Path.cwd()
        self.temporario = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporario.cleanup)
        self.addCleanup(os.chdir, self.diretorio_original)
        os.chdir(self.temporario.name)
        with sqlite3.connect("banco_de_dados.db") as conexao:
            conexao.execute(
                "CREATE TABLE usuarios ("
                "username TEXT UNIQUE NOT NULL, "
                "password_hash TEXT NOT NULL)"
            )
            conexao.executemany(
                "INSERT INTO usuarios (username, password_hash) VALUES (?, ?)",
                [("estudante", self.hash_senha), ("d'oliveira", self.hash_senha)],
            )

    def test_credenciais_validas(self):
        self.assertEqual(
            app.fazer_login("estudante", self.senha), "Acesso Permitido!"
        )

    def test_senha_incorreta(self):
        self.assertEqual(
            app.fazer_login("estudante", "outra-senha-ficticia"), "Acesso Negado."
        )

    def test_usuario_inexistente(self):
        self.assertEqual(
            app.fazer_login("usuario-inexistente", self.senha), "Acesso Negado."
        )

    def test_nome_com_apostrofo(self):
        self.assertEqual(
            app.fazer_login("d'oliveira", self.senha), "Acesso Permitido!"
        )


if __name__ == "__main__":
    unittest.main()
