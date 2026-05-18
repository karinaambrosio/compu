def parser(tokens):
    instrucciones = []
    i = 0
    while i < len(tokens):
        if tokens[i][0] == "CREATE":
            instrucciones.append("CREATE TABLE detectado")
        elif tokens[i][0] == "INSERT":
            instrucciones.append("INSERT INTO detectado")
        elif tokens[i][0] == "SELECT":
            instrucciones.append("SELECT detectado")
        elif tokens[i][0] == "UPDATE":
            instrucciones.append("UPDATE detectado")
        elif tokens[i][0] == "DELETE":
            instrucciones.append("DELETE detectado")
        i += 1
    return instrucciones
