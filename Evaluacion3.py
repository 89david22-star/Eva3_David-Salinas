from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('Pagina Principal.html')

@app.route('/Ejercicio1.html', methods=['GET', 'POST'])
def Ejercicio1():
    resultado = None
    if request.method == 'POST':
        try:
            nota1 = float(request.form['nota1'])
            nota2 = float(request.form['nota2'])
            nota3 = float(request.form['nota3'])
            asistencia = int(request.form['asistencia'])

            if not (10 <= nota1 <= 70 and 10 <= nota2 <= 70 and 10 <= nota3 <= 70 and 0 <= asistencia <= 100):
                resultado = "Error: Valores fuera de rango. Notas (10-70), Asistencia (0-100)."
            else:
                promedio_notas = (nota1 + nota2 + nota3) / 3
                estado = "Aprobado" if promedio_notas >= 40 and asistencia >= 75 else "Reprobado"
                resultado = {
                    'promedio': f"{promedio_notas:.2f}",
                    'estado': estado
                }
        except ValueError:
            resultado = "Error: Por favor, ingrese números válidos."
    return render_template('Ejercicio1.html', resultado=resultado)


@app.route('/Ejercicio2.html', methods=['GET', 'POST'])
def Ejercicio2():
    resultado = None
    if request.method == 'POST':
        nombre1 = request.form['nombre1']
        nombre2 = request.form['nombre2']
        nombre3 = request.form['nombre3']

        nombres = [(nombre1, len(nombre1)), (nombre2, len(nombre2)), (nombre3, len(nombre3))]
        nombres.sort(key=lambda item: item[1], reverse=True)  # Ordenar por longitud descendente

        nombre_mas_largo = nombres[0][0]
        longitud_nombre = nombres[0][1]

        resultado = {
            'nombre_largo': nombre_mas_largo,
            'longitud': longitud_nombre
        }
    return render_template('Ejercicio2.html', resultado=resultado)


if __name__ == '__main__':
    app.run(debug=True)
