from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "cambio-secreto-para-flash"  # puedes cambiarlo

PRICE_PAINT = 9000

# Usuarios pre-registrados según enunciado
USERS = {
    "juan": {"password": "admin", "role": "administrador"},
    "pepe": {"password": "user", "role": "usuario"}
}


@app.route("/")
def index():
    return render_template("index.html")


# --- EJERCICIO 1: calculo de compra de tarros de pintura ---
@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        edad = request.form.get("edad", "").strip()
        tarros = request.form.get("tarros", "").strip()

        # Validaciones simples
        errors = []
        if not nombre:
            errors.append("El nombre es obligatorio.")
        try:
            edad_i = int(edad)
            if edad_i < 0:
                errors.append("La edad debe ser un número entero positivo.")
        except Exception:
            errors.append("Edad debe ser un número entero.")
            edad_i = None

        try:
            tarros_i = int(tarros)
            if tarros_i < 0:
                errors.append("La cantidad de tarros debe ser 0 o mayor.")
        except Exception:
            errors.append("Cantidad de tarros debe ser un número entero.")
            tarros_i = None

        if errors:
            for e in errors:
                flash(e, "error")
            # volver al formulario con los datos ingresados
            return render_template("ejercicio1.html", nombre=nombre, edad=edad, tarros=tarros)

        # Lógica de precios y descuentos
        total_sin_desc = PRICE_PAINT * tarros_i
        descuento_pct = 0.0
        if edad_i >= 18 and edad_i <= 30:
            descuento_pct = 0.15
        elif edad_i > 30:
            descuento_pct = 0.25

        descuento_val = total_sin_desc * descuento_pct
        total_con_desc = total_sin_desc - descuento_val

        # pasar resultado a plantilla
        return render_template(
            "resultado1.html",
            nombre=nombre,
            edad=edad_i,
            tarros=tarros_i,
            precio_unit=PRICE_PAINT,
            total_sin_desc=total_sin_desc,
            descuento_pct=int(descuento_pct * 100),
            descuento_val=int(descuento_val),
            total_con_desc=int(total_con_desc),
        )

    # GET
    return render_template("ejercicio1.html")


# --- EJERCICIO 2: login simple con dos usuarios ---
@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    if request.method == "POST":
        usuario = request.form.get("usuario", "").strip()
        contr = request.form.get("password", "")

        if not usuario or not contr:
            flash("Usuario y contraseña son obligatorios.", "error")
            return render_template("ejercicio2.html", usuario=usuario)

        user = USERS.get(usuario)
        if user and user["password"] == contr:

            role = user["role"]
            if usuario == "juan":
                # según el enunciado muestra mensaje distinto
                mensaje = f"Bienvenido administrador {usuario}"
            elif usuario == "pepe":
                mensaje = f"Bienvenido usuario {usuario}"
            else:
                mensaje = f"Bienvenido {usuario}"
            return render_template("resultado2.html", mensaje=mensaje)
        else:
            flash("Usuario o contraseña incorrectos.", "error")
            return render_template("ejercicio2.html", usuario=usuario)

    return render_template("ejercicio2.html")



@app.route("/about")
def about():
    return "<p>Aplicación de ejemplo - Examen Flask</p>"


if __name__ == "__main__":
    app.run(debug=True)
