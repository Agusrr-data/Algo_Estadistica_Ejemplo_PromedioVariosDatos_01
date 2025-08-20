# 📊 Promedio de Varios Datos

## 📝 Nombre del algoritmo o proyecto

**Promedio de varios datos**

## 📂 Área

**Algoritmos**

## 📂 Subárea

**Estadística**

## 🏷 Tipo

**Ejemplo**

## 📝 Descripción

Este programa calcula el **promedio de varias calificaciones** ingresadas por el usuario, mostrando además la **nota máxima, mínima y un resumen completo de las calificaciones**.

Durante su elaboración se consideraron los siguientes **controles de calidad**:

- Validación de entradas para asegurar que solo se ingresen números dentro del rango 0.00 a 10.00.
- Manejo de errores para entradas no numéricas o inválidas.
- Control de finalización mediante la palabra `"OK"` sin importar mayúsculas o minúsculas.
- Registro de todas las calificaciones válidas en una lista para cálculos posteriores.
- Cálculo seguro del promedio, nota máxima y mínima solo si existen calificaciones válidas.
- Mensajes claros de advertencia y confirmación para guiar al usuario.

## 💻 Tecnologías empleadas

**Python**

## 👤 Autor

**Agusrr-data**

---

## ⚙️ Funcionamiento del código

1. **Inicio y presentación**  
   El programa muestra un mensaje de bienvenida indicando que calcula el promedio de varias calificaciones.

2. **Lectura de entradas**

   - Se solicita al usuario ingresar calificaciones en el rango de 0.00 a 10.00.
   - Las calificaciones se almacenan en una lista.
   - El ingreso termina cuando el usuario escribe `"OK"` (mayúsculas o minúsculas).
   - Se valida cada entrada:
     - Debe ser un número decimal entre 0 y 10.
     - Si la entrada no es válida, se muestra un mensaje de advertencia y se solicita nuevamente.

3. **Proceso**  
   Una vez finalizadas las entradas válidas, se calcula:

   - **Promedio**: suma de las calificaciones dividido por la cantidad de calificaciones.
   - **Nota máxima**: la calificación más alta ingresada.
   - **Nota mínima**: la calificación más baja ingresada.

4. **Salida**  
   Si se ingresaron calificaciones válidas, se imprime un **reporte completo** con:

   - Número total de calificaciones.
   - Lista de calificaciones ingresadas.
   - Nota máxima y mínima.
   - Promedio redondeado a 2 decimales.  
     Si no se ingresaron calificaciones válidas, se muestra un mensaje de error indicando que no hay datos.

5. **Finalización**  
   Mensaje de despedida y cierre del programa.

---

## 📑 Pseudocódigo

```pseudocode
INICIO

IMPRIMIR "Calculadora de Promedio de Varias Calificaciones"

# ---- ENTRADAS ----
calificaciones ← lista vacía

MIENTRAS VERDADERO HACER

    LEER entrada
    SI entrada.lower() = "ok" ENTONCES
        SALIR DEL BUCLE
    FIN SI

    INTENTAR
        calificacion ← convertir entrada a decimal
        SI 0 ≤ calificacion ≤ 10 ENTONCES
            AGREGAR calificacion A calificaciones
        SINO
            IMPRIMIR "La calificación debe estar entre 0.00 y 10.00."
        FIN SI
    CAPTURAR ERROR
        IMPRIMIR "Dato inválido. Ingrese un número válido o 'OK' para terminar."
    FIN INTENTAR

FIN MIENTRAS

# ---- PROCESO ----
SI tamaño(calificaciones) > 0 ENTONCES
    promedio ← SUMA(calificaciones) / tamaño(calificaciones)
    nota_maxima ← MAX(calificaciones)
    nota_minima ← MIN(calificaciones)

# ---- SALIDA ----
SI tamaño(calificaciones) > 0 ENTONCES
    IMPRIMIR "---- REPORTE FINAL ----"
    IMPRIMIR "Cantidad de calificaciones:", tamaño(calificaciones)
    IMPRIMIR "Calificaciones ingresadas:", calificaciones
    IMPRIMIR "Nota más alta:", nota_maxima
    IMPRIMIR "Nota más baja:", nota_minima
    IMPRIMIR "Promedio:", redondear(promedio, 2)
    IMPRIMIR "Gracias por utilizar nuestro algoritmo. ¡Vuelva pronto!"
SINO
    IMPRIMIR "No se ingresaron calificaciones válidas. Intente de nuevo."

FIN
```
