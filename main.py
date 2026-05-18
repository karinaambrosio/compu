from lexer import lexer
from parser_sql import parser
from semantic import semantic
from generator import generar_html, guardar_html

def main():
    with open("entrada.sql", "r", encoding="utf-8") as f:
        code = f.read()

    tokens, errores_lexicos = lexer(code)
    instrucciones = parser(tokens)
    tablas, registros, errores_semanticos = semantic(tokens)

    todos_errores = errores_lexicos + errores_semanticos
    if todos_errores:
        print("❌ Errores encontrados:")
        for e in todos_errores:
            print("-", e)
    else:
        html = generar_html(tablas, registros)
        guardar_html(html)
        print("✅ Archivo HTML generado correctamente.")

if __name__ == "__main__":
    main()
