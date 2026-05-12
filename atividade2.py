from flask import Flask

app = Flask(__name__)

@app.route('/')
def curriculo():
 return """
<h1>Currículo</h1>

<h2>Dados Pessoais</h2>
<p><strong>Nome:</strong> Juan Leonel</p>
<p><strong>Email:</strong> juan@email.com</p>
<p><strong>Telefone:</strong> (31) 99999-9999</p>

<h2>Objetivo</h2>
<p>Atuar na área de tecnologia e desenvolvimento de sistemas.</p>

<h2>Formação</h2>
<p>Curso Técnico em Informática</p>

<h2>Habilidades</h2>
<ul>
<li>Python</li>
<li>C#</li>
<li>HTML</li>
</ul>
"""

if __name__ == '__main__':
 app.run(debug=True)