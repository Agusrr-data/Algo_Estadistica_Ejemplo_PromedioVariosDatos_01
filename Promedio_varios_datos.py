# PROMEDIO DE VARIAS CALIFICACIONES
# Autor: Agusrr-data
# Descripción: Calcula el promedio de varias calificaciones ingresadas por el usuario,
#              mostrando además la nota máxima, mínima y un resumen completo.

print("----------------------------------------------")
print("Calculadora de Promedio de Varias Calificaciones")
print("----------------------------------------------")

# ---- ENTRADAS ----
# Lista para almacenar calificaciones ingresadas por el usuario
calificaciones = []

# LECTURA DE ENTRADAS
while True:
    entrada = input("Ingrese las calificaciones en el rango de 0.00 a 10.00. Al finalizar, escriba 'OK': ")
    
    # Salir del bucle si el usuario termina
    if entrada.lower() == "ok":
        break

    # Validación de entrada
    try:
        calificacion = float(entrada)
        if 0 <= calificacion <= 10:
            calificaciones.append(calificacion)
        else:
            print("⚠️ La calificación debe estar entre 0.00 y 10.00.")
    except ValueError:
        print("⚠️ Dato inválido. Ingrese un número válido o 'OK' para terminar.")

# ---- PROCESO ----
if calificaciones:
    promedio = sum(calificaciones) / len(calificaciones)
    nota_maxima = max(calificaciones)
    nota_minima = min(calificaciones)

# ---- SALIDA ----
if calificaciones:
    print("\n---- REPORTE FINAL ----")
    print(f"Cantidad de calificaciones: {len(calificaciones)}")
    print(f"Calificaciones ingresadas: {calificaciones}")
    print(f"Nota más alta: {nota_maxima}")
    print(f"Nota más baja: {nota_minima}")
    print(f"Promedio: {round(promedio, 2)}")
    print("----------------------------------------------")
    print("Gracias por utilizar nuestro algoritmo. ¡Vuelva pronto!")
    print("----------------------------------------------")
else:
    print("No se ingresaron calificaciones válidas. Intente de nuevo.")
