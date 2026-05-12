from flask import Flask, request
from datetime import datetime
import requests

app = Flask(__name__)

@app.route('/')
def home():

    ip = request.remote_addr
    user_agent = request.headers.get('User-Agent')

    try:
        response = requests.get(f"http://ip-api.com/json/{ip}")
        data = response.json()

        pais = data.get("country", "Desconocido")
        isp = data.get("isp", "Desconocido")

    except:
        pais = "No disponible"
        isp = "No disponible"

    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open("visitas.txt", "a", encoding="utf-8") as f:
        f.write(f"""
Fecha: {fecha}
IP: {ip}
Dispositivo: {user_agent}
País: {pais}
ISP: {isp}
------------------------
""")

    return """
<!DOCTYPE html>
<html>
<head>
<title>Video App</title>
<style>
body{margin:0;background:black;color:white;font-family:Arial;display:flex;justify-content:center;align-items:center;height:100vh;}
.app{width:320px;height:600px;background:#000;border-radius:25px;border:1px solid #222;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;}
.loader{width:60px;height:60px;border:5px solid #222;border-top:5px solid #ff2d55;border-radius:50%;animation:spin 1s linear infinite;}
@keyframes spin{from{transform:rotate(0deg);}to{transform:rotate(360deg);}}
h2{margin-top:20px;}
p{color:gray;font-size:13px;}
</style>
</head>
<body>
<div class="app">
<div class="loader"></div>
<h2>Error de carga</h2>
<p>Este contenido no está disponible</p>
</div>
</body>
</html>
"""

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)