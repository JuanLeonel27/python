from flask import Flask

app = Flask(__name__)

@app.route('/decorator')
def decorator():
  return """
<h1>Decorator em Python</h1>

<p>
Um decorator em Python é um recurso usado para modificar ou adicionar
funcionalidades a uma função sem alterar diretamente seu código.
</p>

<p>
Ele serve para reutilizar código, organizar funcionalidades e facilitar
tarefas como autenticação, logs e validações.
</p>

<p>
No Flask, decorators são utilizados para definir rotas.
Exemplo: @app.route('/decorator')
</p>
"""

if __name__ == '__main__':
  app.run(debug=True)