# Análisis de Temperaturas en la Estación de 4 Vientos (Madrid)

Este proyecto analiza la evolución de las **temperaturas máximas y mínimas** registradas en la estación climatológica de **4 Vientos (Madrid)**, cuyo número de estación es **3196**.

---

## 🔹 Obtención de los datos
Los datos se obtienen desde la **API de AEMET** utilizando el script `data.py`.  
Este script consulta la API, descarga la información y la guarda en un archivo **CSV** para su posterior análisis.

⚠️ **Nota importante sobre la API de AEMET:**
- Si realizas peticiones demasiado seguidas, te obliga a esperar **1 minuto** antes de volver a acceder.  
- Es común que el servidor de AEMET falle temporalmente, lo que puede ocasionar errores de conexión.

---

## 🔹 Preparación del entorno
Antes de comenzar, se recomienda crear un entorno de Python con las librerías necesarias.  
Toda la información sobre dependencias se encuentra en el archivo **`environment.yml`**.

## 🔹 Procesamiento de los datos

1. **Carga del CSV** en un `DataFrame` de Pandas.

2. **Selección de columnas relevantes** y renombrado de las mismas.

3. **Tratamiento de fechas:**
   - Separación de la columna `fecha` en dos nuevas columnas:
     - `año`
     - `mes`
   - Organización de los meses en orden cronológico (enero → diciembre).

4. **Limpieza de valores de máximos y mínimos absolutos:**
   - Estas columnas incluyen el día entre paréntesis.
   - Se extrae esa información en una nueva columna `día`.

5. **Eliminación de valores vacíos** para trabajar con datos consistentes.

---

## 🔹 Análisis y visualización

Se realizan distintas representaciones gráficas de los datos:

- **Temperaturas máximas medias anuales**  
- **Temperaturas mínimas medias anuales**  
- **Comparación en una sola gráfica** de máximas y mínimas anuales  

Estas gráficas permiten observar la evolución de las temperaturas en Madrid a lo largo de los años.

