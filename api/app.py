from flask import Flask, render_template, redirect, request, flash
from flask_mail import Mail, Message
from dotenv import load_dotenv
import os
import traceback

load_dotenv()

app = Flask(__name__)

app.secret_key = "dev-secret-key-change-me"

mail_settings = {
    "MAIL_SERVER": "smtp.gmail.com",
    "MAIL_PORT": 465,
    "MAIL_USE_SSL": True,
    "MAIL_USERNAME": os.getenv("EMAIL"),
    "MAIL_PASSWORD": os.getenv("SENHA"),
}

app.config.update(mail_settings)
mail = Mail(app)

# Destino = meu próprio e-mail
DESTINO = os.getenv("EMAIL")


class Contato:
    def __init__(self, nome: str, email: str, mensagem: str):
        self.nome = nome
        self.email = email
        self.mensagem = mensagem


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/send", methods=["POST"])
def send():
    try:
        formContato = Contato(
            request.form.get("nome", "").strip(),
            request.form.get("email", "").strip(),
            request.form.get("mensagem", "").strip()
        )

        if not (formContato.nome and formContato.email and formContato.mensagem):
            flash("Preencha todos os campos para enviar a mensagem.")
            return redirect("/#contato")

        if "@" not in formContato.email:
            flash("Informe um e-mail válido.")
            return redirect("/#contato")

        msg = Message(
            subject=f"{formContato.nome} te enviou uma mensagem no portfólio",
            sender=app.config.get("MAIL_USERNAME"),
            recipients=[DESTINO],
            body=f"""{formContato.nome} ({formContato.email}) enviou a seguinte mensagem:

{formContato.mensagem}
"""
        )

        mail.send(msg)
        flash("Mensagem enviada com sucesso! ✅")
        return redirect("/#contato")

    except Exception:
        traceback.print_exc()
        flash("Não foi possível enviar a mensagem agora. Tente novamente em instantes.")
        return redirect("/#contato")


if __name__ == "__main__":
    app.run(debug=True)
