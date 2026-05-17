from flask import Flask, render_template

app = Flask(__name__)       


# Questao 1
@app.route("/login")
def login():
    return render_template("login.html")

# Questao 2
@app.route("/alunos")
def aluno():
    alunos = [["Alice",12345678],["Leôrio",9876543],["Alphonse",45634523],["David",87654321]]
    return render_template("alunos.html", alunos=alunos)

# Questao 3
@app.route("/arearestrita/<int:id>")
def area_restrira(id):
    if id == 1 :
        return "Cadeado fechado"
    if id == 2 :
        return "Cadeado aberto"

# Questao 4
@app.route("/operacao/<tipo>/<op1>/<op2>")
def operacao(tipo, op1, op2):
    if tipo == "sum":
        return str(float(op1) + float(op2))
    if tipo == "sub":
        return str(float(op1) - float(op2))
    if tipo == "mult":
        return str(float(op1) * float(op2))
    if tipo == "div":
        return str(float(op1) / float(op2))



if __name__ == "__main__":
    app.run(debug=True)

