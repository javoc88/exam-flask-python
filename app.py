from flask import Flask, render_template, request

app = Flask(__name__)

# Constantes del programa
PRECIO_TARRO = 9000

# Usuarios registrados
USUARIOS_REGISTRADOS = {
    "juan": {"password": "admin", "rol": "administrador"},
    "pepe": {"password": "user", "rol": "usuario"},
}


def calcular_compra(edad: int, cantidad: int) -> dict:
    # Calcular valor de compra antes de aplicar descuentos
    total_sin_descuento = cantidad * PRECIO_TARRO
    # Determinar el porcentaje de descuento
    if edad > 30:
        porcentaje_descuento = 0.25
    elif 18 <= edad <= 30:
        porcentaje_descuento = 0.15
    else:
        porcentaje_descuento = 0.0

    # Calcular monto de descuento y total final
    monto_descuento = round(total_sin_descuento * porcentaje_descuento)
    total_a_pagar = total_sin_descuento - monto_descuento

    return {
        "porcentaje": int(porcentaje_descuento * 100),
        "monto_descuento": monto_descuento,  # <-- Monto en dinero
        "total_sin_descuento": total_sin_descuento,
        "total_a_pagar": total_a_pagar,
    }

# Verificar credenciales de usuario registrado
def verificar_login(nombre: str, password: str) -> str:
    usuario = USUARIOS_REGISTRADOS.get(nombre)
    if usuario is not None and usuario["password"] == password:
        return f"Bienvenido {usuario['rol']} {nombre}"
    return "Usuario o contraseña incorrectos"


# Mostrar menú principal
@app.route("/")
def index():
    return render_template("index.html")

# Formulario cálculo de compras
@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    resultado = None
    error = None

    if request.method == "POST":
        # Recuperar y limpiar datos enviados
        nombre = request.form.get("nombre", "").strip()
        edad_raw = request.form.get("edad", "").strip()
        cantidad_raw = request.form.get("cantidad", "").strip()

        # Comprobar campos completados
        if not nombre or not edad_raw or not cantidad_raw:
            error = "Por favor completa todos los campos."
        else:
            try:
                edad = int(edad_raw)
                cantidad = int(cantidad_raw)

                # Validar edad y cantidad
                if edad < 0 or cantidad <= 0:
                    error = "Ingresa una edad válida y una cantidad mayor a 0."
                else:
                    # Ejecutar el cálculo
                    calculo = calcular_compra(edad, cantidad)
                    resultado = {
                        "nombre": nombre,
                        "edad": edad,
                        "cantidad": cantidad,
                        **calculo,
                    }
            except ValueError:
                error = "La edad y la cantidad deben ser números enteros."

    return render_template("ejercicio1.html", resultado=resultado, error=error)


# Procesar formulario inicio de sesión
@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    mensaje = None

    if request.method == "POST":
        # Recuperar credenciales ingresadas
        nombre = request.form.get("nombre", "").strip()
        password = request.form.get("password", "")
        # Comprobar credenciales y obtener mensaje correspondiente
        mensaje = verificar_login(nombre, password)

    return render_template("ejercicio2.html", mensaje=mensaje)


if __name__ == "__main__":
    app.run(debug=True)