#Jorge Luis Estrella Monroy
#Grupo: 213022_981
#Programa: Ingenieria Electronica
#Codigo Fuente: Autoria Propia

HORAS_SEMANALES = 40
DIAS_SEMANA = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]


def validar_matriz_horas(matriz, cantidad_recursos = 4 ):
    """Valida que existan 4 filas con nombre y 5 valores numéricos no negativos."""
    if not isinstance(matriz, list) or len(matriz) != cantidad_recursos:
        raise ValueError(f"Se esperan exactamente {cantidad_recursos} recursos en la matriz.")

    for indice_fila, fila in enumerate(matriz):
        if not isinstance(fila, list) or len(fila) != 1 + len(DIAS_SEMANA):
            raise ValueError(
                f"La fila {indice_fila} debe tener formato: "
                "[Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]."
            )

        nombre = fila[0]
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError(f"El nombre en la fila {indice_fila} debe ser un texto no vacío.")

        # Se omite el índice 0 (nombre) mediante slicing para validar solo las horas
        for dia, horas in zip(DIAS_SEMANA, fila[1:]):
            if isinstance(horas, bool) or not isinstance(horas, (int, float)):
                raise TypeError(f"Las horas de {nombre} el {dia} deben ser numéricas.")
            if horas < 0:
                raise ValueError(f"Las horas de {nombre} el {dia} no pueden ser negativas.")


def sumar_horas_fila(horas_semana):
    """Suma las horas de lunes a viernes de un recurso."""
    total = 0.0
    for hora in horas_semana:
        total += hora
    return total


def evaluar_jornada_recurso(horas_semana, umbral = HORAS_SEMANALES):
    """Calcula el total de horas semanales y devuelve (total_horas, clasificacion)."""
    total_horas = sumar_horas_fila(horas_semana)
    if total_horas > umbral:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
    return total_horas, clasificacion


def construir_informe_semanal(matriz):
    """Genera el informe ordenado por persona a partir de la matriz de horas."""
    validar_matriz_horas(matriz)
    informe = []

    for fila in matriz:
        nombre = fila[0]
        horas_lunes_a_viernes = fila[1:]  # Salta la columna 0 (nombre)
        total_horas, clasificacion = evaluar_jornada_recurso(horas_lunes_a_viernes)

        informe.append({
            "nombre": nombre,
            "total_horas": total_horas,
            "clasificacion": clasificacion
        })

    return informe

def imprimir_informe(informe):
    """Muestra en consola un reporte enmarcado por cada persona."""
    ancho = 46
    linea = "=" * ancho

    for registro in informe:
        titulo = f"Reporte semanal: {registro['nombre']}"
        print(linea)
        print(titulo.center(ancho))
        print(linea)
        print(f"Recurso: {registro['nombre']}")
        print(f"Total horas semanales: {registro['total_horas']:.2f}")
        print(f"Clasificación de jornada: {registro['clasificacion']}")
        print(linea)
        print()

def main():
    """Ejecuta el procesamiento y muestra el informe de las horas semanales."""
    matriz_equipo = [
        ["Jorge", 8, 8, 8, 8, 8], # 40 -> Horario estándar
        ["Luis", 9, 8.5, 9, 8, 7], # 41.5 -> Sobretiempo
        ["Noah", 7, 7, 8, 7.5, 6.5], # 36.0 -> Horario estándar
        ["Maria", 10, 8, 8, 9, 8], # 43 -> Sobretiempo
    ]

    try:
        informe = construir_informe_semanal(matriz_equipo)
        imprimir_informe(informe)
    except (ValueError, TypeError) as error:
        print(f"Error al procesar la matriz: {error}")


if __name__ == "__main__":
    main()