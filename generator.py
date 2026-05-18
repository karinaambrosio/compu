from tkinter import filedialog

def generar_html(tablas_dict, registros_dict):
    html = """
    <html>
    <head>
        <title>Tablas SQL</title>
        <style>
            body { font-family: Arial; background-color: #f8f9fa; }
            h2 { text-align: center; color: #007BFF; }
            table { border-collapse: collapse; margin: 20px auto; width: 80%; box-shadow: 0 0 10px #ccc; }
            th { background-color: #007BFF; color: white; padding: 10px; }
            td { border: 1px solid #ddd; padding: 8px; }
            tr:nth-child(even) { background-color: #f2f2f2; }
            tr:hover { background-color: #d6e9f7; }
        </style>
    </head>
    <body>
    <h2>Tablas generadas por el compilador</h2>
    """
    for nombre_tabla, columnas in tablas_dict.items():
        html += f"<h3 style='text-align:center;color:#333;'>{nombre_tabla.capitalize()}</h3>"
        html += "<table><tr>"
        for col in columnas:
            html += f"<th>{col}</th>"
        html += "</tr>\n"
        for fila in registros_dict[nombre_tabla]:
            html += "<tr>"
            for valor in fila:
                html += f"<td>{valor}</td>"
            html += "</tr>\n"
        html += "</table>\n"
    html += "</body></html>"
    return html

def guardar_html(html):
    archivo = filedialog.asksaveasfilename(
        defaultextension=".html",
        filetypes=[("Archivos HTML", "*.html")],
        title="Guardar archivo HTML como..."
    )
    if archivo:
        with open(archivo, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"✅ Archivo guardado en: {archivo}")
