from flask import Flask, render_template, request # pyright: ignore[reportMissingImports]

app = Flask(__name__)

quiz = [
    {"pergunta":"1. Qual tag HTML é usada para vincular CSS?",
     "opcoes":{"a":"<style>","b":"<link>","c":"<script>","d":"<href>"},
     "correta":"b"},

    {"pergunta":"2. Qual seletor CSS tem maior especificidade?",
     "opcoes":{"a":".classe","b":"*","c":"#id","d":"p"},
     "correta":"c"},

    {"pergunta":"3. Qual é a função da tag <a> em HTML?",
     "opcoes":{"a":"Exibir imagens","b":"Criar links","c":"Inserir áudio","d":"Criar tabelas"},
     "correta":"b"},

    {"pergunta":"4. Qual propriedade CSS altera a cor do texto?",
     "opcoes":{"a":"font-style","b":"color","c":"text-align","d":"background-color"},
     "correta":"b"},

    {"pergunta":"5. Qual atributo HTML exibe um texto alternativo em uma imagem?",
     "opcoes":{"a":"alt","b":"title","c":"src","d":"description"},
     "correta":"a"}
]

@app.route("/", methods=["GET", "POST"])
def index():
    respostas = request.form
    pontos = 0
    feedback = []

    # Calcula pontos e feedback
    for i, q in enumerate(quiz):
        key = f"q{i}"
        if key in respostas:
            if respostas[key] == q["correta"]:
                pontos += 10
                feedback.append(f"Pergunta {i+1}: correta (+10 pontos)")
            else:
                feedback.append(f"Pergunta {i+1}: errada (resposta certa: {q['correta']})")

    ver_pontos = "ver_pontos" in request.form

    return render_template("index.html", quiz=quiz, respostas=respostas, pontos=pontos if ver_pontos or pontos>0 else None, feedback=feedback)

if __name__ == "__main__":
    app.run(debug=True)
