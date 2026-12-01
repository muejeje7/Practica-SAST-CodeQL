import sqlite3
import subprocess
import ipaddress
import platform
from flask import Flask, request

app = Flask(__name__)

# Vulnerabilidad 1: SQL Injection (CWE-89)
@app.route("/usuario")
def obtener_usuario():
    username = request.args.get("username")
    conn = sqlite3.connect("usuarios.db")
    cursor = conn.cursor()
    # Concatenación insegura
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    return str(cursor.fetchall())

# Vulnerabilidad 2: Command Injection (CWE-78)

@app.route("/ping")
def hacer_ping():
    ip = request.args.get("ip", "").strip()

    # Validar la dirección IP
    try:
        ip_validada = ipaddress.ip_address(ip)
    except ValueError:
        return "Dirección IP inválida", 400

    # Adaptar el comando al sistema operativo
    parametro = "-n" if platform.system() == "Windows" else "-c"

    # Ejecutar sin utilizar una shell
    comando = [
        "ping",
        parametro,
        "1",
        str(ip_validada)
    ]

    try:
        resultado = subprocess.run(
            comando,
            shell=False,
            capture_output=True,
            text=True,
            timeout=5,
            check=True
        )
        return resultado.stdout

    except subprocess.TimeoutExpired:
        return "El comando excedió el tiempo permitido", 504

    except subprocess.CalledProcessError:
        return "No fue posible completar el ping", 502


if __name__ == "__main__":
    app.run(debug=True)
