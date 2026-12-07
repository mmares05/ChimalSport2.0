
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "cimalsport_clave_local"

eventos = [
    {
        "nombre": "Torneo de fútbol",
        "fecha": "15 de diciembre",
        "hora": "10:00 AM",
        "categoria": "Fútbol",
        "descripcion": "Participa en nuestro torneo de fútbol."
    },
    {
        "nombre": "Torneo de básquetbol",
        "fecha": "18 de diciembre",
        "hora": "12:00 PM",
        "categoria": "Básquetbol",
        "descripcion": "Demuestra tus habilidades en la cancha."
    },
    {
        "nombre": "Competencia de atletismo",
        "fecha": "20 de diciembre",
        "hora": "9:00 AM",
        "categoria": "Atletismo",
        "descripcion": "Participa en nuestra competencia deportiva."
    }
]

inscripciones = []


@app.route("/")
def inicio():
    return render_template("index.html", )

@app.route("/galeria")
def galeria():
    return render_template("galeria.html")

@app.route("/contacto")
def contacto():
    return render_template("contacto.html")

@app.route("/eventos")
def ver_eventos():
    return render_template("eventos.html", eventos=eventos)

@app.route("/info")
def info():
    return render_template("info.html")

@app.route("/inscripciones")
def inscripciones():
    return render_template("inscripciones.html")

@app.route("/instalaciones")
def instalaciones():
    return render_template("instalaciones.html")

@app.route("/noticias")
def noticias():
    return render_template("noticias.html")

@app.route("/resultados")
def resultados():
    return render_template("resultados.html")


@app.route("/inscripcion", methods=["POST"])
def inscripcion():
    nombre = request.form.get("nombre", "").strip()
    correo = request.form.get("correo", "").strip()
    telefono = request.form.get("telefono", "").strip()
    deporte = request.form.get("deporte", "").strip()

    if not all([nombre, correo, telefono, deporte]):
        flash("Completa todos los campos.", "error")
        return redirect(url_for("inicio"))

    inscripciones.append({
        "nombre": nombre,
        "correo": correo,
        "telefono": telefono,
        "deporte": deporte
    })

    flash("¡Tu inscripción fue recibida correctamente!", "success")
    return redirect(url_for("inicio"))


if __name__ == "__main__":
    app.run(debug=True)
