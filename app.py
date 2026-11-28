from flask import Flask, render_template, request

app = Flask(__name__)

PRECIO_TARRO = 9000
USUARIOS = {
    "juan": {"contrasena": "admin", "tipo": "administrador"},
    "pepe": {"contrasena": "user", "tipo": "usuario"},
}


def calcular_compra(edad, cantidad):
    total_sin_descuento = PRECIO_TARRO * cantidad
    if 18 <= edad <= 30:
        porcentaje_descuento = 15
    elif edad > 30:
        porcentaje_descuento = 25
    else:
        porcentaje_descuento = 0
    monto_descuento = total_sin_descuento * porcentaje_descuento // 100
    total_a_pagar = total_sin_descuento - monto_descuento
    return total_sin_descuento, porcentaje_descuento, monto_descuento, total_a_pagar


def validar_credenciales(nombre, contrasena):
    usuario = USUARIOS.get(nombre.strip().lower())
    if usuario and usuario["contrasena"] == contrasena:
        return usuario["tipo"]
    return None


def formato_pesos(valor):
    return f"${valor:,.0f}".replace(",", ".")


@app.template_filter("pesos")
def pesos(valor):
    return formato_pesos(valor)


@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/ejercicio1")
def ejercicio1():
    return render_template("ejercicio1.html")


@app.route("/ejercicio1/calcular", methods=["POST"])
def calcular_ejercicio1():
    nombre = request.form.get("nombre", "").strip()
    try:
        edad = int(request.form.get("edad", ""))
        cantidad = int(request.form.get("cantidad", ""))
    except (TypeError, ValueError):
        return render_template("ejercicio1.html", error="Ingresa una edad y una cantidad válidas.", nombre=nombre), 400

    if not nombre or edad < 0 or cantidad <= 0:
        return render_template("ejercicio1.html", error="Completa todos los datos. La edad no puede ser negativa y la cantidad debe ser mayor que cero.", nombre=nombre, edad=edad, cantidad=cantidad), 400

    total, porcentaje, descuento, pagar = calcular_compra(edad, cantidad)
    return render_template(
        "resultado.html",
        tipo="compra",
        nombre=nombre,
        edad=edad,
        cantidad=cantidad,
        total=total,
        porcentaje=porcentaje,
        descuento=descuento,
        pagar=pagar,
    )


@app.route("/ejercicio2")
def ejercicio2():
    return render_template("ejercicio2.html")


@app.route("/ejercicio2/verificar", methods=["POST"])
def verificar_ejercicio2():
    nombre = request.form.get("nombre", "").strip().lower()
    contrasena = request.form.get("contrasena", "")
    tipo = validar_credenciales(nombre, contrasena)
    if tipo == "administrador":
        mensaje = f"Bienvenido administrador {nombre}"
        correcto = True
    elif tipo == "usuario":
        mensaje = f"Bienvenido usuario {nombre}"
        correcto = True
    else:
        mensaje = "Usuario o contraseña incorrectos"
        correcto = False
    return render_template("resultado.html", tipo="sesion", mensaje=mensaje, correcto=correcto)


if __name__ == "__main__":
    app.run()
