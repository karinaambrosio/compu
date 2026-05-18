tablas = {}
registros = {}

def semantic(tokens):
    global tablas, registros
    errores = []
    i = 0
    while i < len(tokens):
        # CREATE TABLE
        if tokens[i][0] == "CREATE" and tokens[i+1][0] == "TABLE":
            nombre_tabla = tokens[i+2][1]
            columnas = []
            j = i+3
            while tokens[j][1] != ")":
                if tokens[j][0] == "SYMBOL":
                    j += 1
                    continue
                if tokens[j][0] == "ID":
                    columnas.append(tokens[j][1])
                j += 1
            tablas[nombre_tabla] = columnas
            registros[nombre_tabla] = []

        # INSERT INTO
        if tokens[i][0] == "INSERT" and tokens[i+1][0] == "INTO":
            nombre_tabla = tokens[i+2][1]
            if nombre_tabla not in tablas:
                errores.append(f"Error semántico: la tabla '{nombre_tabla}' no existe")
            else:
                valores = []
                j = i+4
                while tokens[j][1] != ")":
                    if tokens[j][0] in ["NUM", "STRING"]:
                        valores.append(tokens[j][1].strip("'"))
                    j += 1
                registros[nombre_tabla].append(valores)

        # UPDATE
        if tokens[i][0] == "UPDATE":
            nombre_tabla = tokens[i+1][1]
            if nombre_tabla not in tablas:
                errores.append(f"Error semántico: la tabla '{nombre_tabla}' no existe")
            else:
                errores.append(f"UPDATE en tabla '{nombre_tabla}' detectado (no implementado aún)")

        # DELETE
        if tokens[i][0] == "DELETE":
            nombre_tabla = tokens[i+2][1] if tokens[i+1][0] == "FROM" else None
            if not nombre_tabla or nombre_tabla not in tablas:
                errores.append(f"Error semántico: la tabla '{nombre_tabla}' no existe")
            else:
                errores.append(f"DELETE en tabla '{nombre_tabla}' detectado (no implementado aún)")
        i += 1
    return tablas, registros, errores
