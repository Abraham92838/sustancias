from flask import Flask, render_template
import os

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/sustancia')
def sustancia():
    return render_template('sustancia.html')

@app.route('/Consecuencias')
def Consecuencias():
    return render_template('Consecuencias.html')

@app.route('/prevencion')
def prevencion():
    return render_template('prevencion.html')

@app.route('/ayuda')
def ayuda():
    return render_template('ayuda.html')

@app.route('/mitos')
def mitos():
    return render_template('mitos.html')

@app.route('/riesgos')
def riesgos():
    return render_template('riesgos.html')

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)