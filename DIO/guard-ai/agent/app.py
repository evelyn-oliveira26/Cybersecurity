import hashlib
import hmac
import secrets
import sqlite3


_ITERACOES_PBKDF2 = 600_000
_TAMANHO_SALT = 16
_HASH_DUMMY = (
    f"pbkdf2_sha256${_ITERACOES_PBKDF2}$"
    f"{'00' * _TAMANHO_SALT}${'00' * hashlib.sha256().digest_size}"
)


def gerar_hash_senha(senha):
    """Gera um hash PBKDF2-SHA256 com salt aleatório para armazenamento."""
    if not isinstance(senha, str):
        raise TypeError("A senha precisa ser uma string.")

    salt = secrets.token_bytes(_TAMANHO_SALT)
    digest = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, _ITERACOES_PBKDF2
    )
    return f"pbkdf2_sha256${_ITERACOES_PBKDF2}${salt.hex()}${digest.hex()}"


def _senha_corresponde(senha, hash_armazenado):
    if not isinstance(senha, str) or not isinstance(hash_armazenado, str):
        return False

    try:
        algoritmo, iteracoes, salt_hex, digest_hex = hash_armazenado.split("$")
        salt = bytes.fromhex(salt_hex)
        digest_armazenado = bytes.fromhex(digest_hex)
        if (
            algoritmo != "pbkdf2_sha256"
            or int(iteracoes) != _ITERACOES_PBKDF2
            or len(salt) != _TAMANHO_SALT
            or len(digest_armazenado) != hashlib.sha256().digest_size
        ):
            return False
    except (ValueError, TypeError):
        return False

    digest_calculado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, _ITERACOES_PBKDF2
    )
    return hmac.compare_digest(digest_calculado, digest_armazenado)


def fazer_login(usuario, senha):
    query = "SELECT password_hash FROM usuarios WHERE username = ? LIMIT 1"
    conexao = sqlite3.connect("banco_de_dados.db")

    try:
        resultado = conexao.execute(query, (usuario,)).fetchone()
    finally:
        conexao.close()

    hash_armazenado = resultado[0] if resultado else _HASH_DUMMY
    senha_valida = _senha_corresponde(senha, hash_armazenado)
    if resultado and senha_valida:
        return "Acesso Permitido!"
    return "Acesso Negado."
