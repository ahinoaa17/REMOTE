from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1>Mi primera app Flask</h1>
    <p>Funcionando correctamente 🚀</p>
    """

if __name__ == '__main__':
    app.run(debug=True)