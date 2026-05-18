import re

tokens = [
    ("COMMENT", r"--[^\n]*"),  # Ignora comentarios tipo SQL
    ("CREATE", r"\bCREATE\b"),
    ("TABLE", r"\bTABLE\b"),
    ("INSERT", r"\bINSERT\b"),
    ("INTO", r"\bINTO\b"),
    ("VALUES", r"\bVALUES\b"),
    ("SELECT", r"\bSELECT\b"),
    ("FROM", r"\bFROM\b"),
    ("WHERE", r"\bWHERE\b"),
    ("UPDATE", r"\bUPDATE\b"),
    ("SET", r"\bSET\b"),
    ("DELETE", r"\bDELETE\b"),
    ("INT", r"\bINT\b"),
    ("VARCHAR", r"\bVARCHAR\b"),
    ("ID", r"[a-zA-Z_][a-zA-Z0-9_]*"),
    ("NUM", r"\d+"),
    ("STRING", r"'[^']*'"),
    ("SYMBOL", r"[(),;:*<>:.-]"),  # Incluye el guion '-'
    ("SPACE", r"[ \t\n]+"),
]

def lexer(code):
    pos = 0
    linea = 1
    columna = 1
    resultado = []
    errores = []
    while pos < len(code):
        match = None
        for tipo, patron in tokens:
            regex = re.compile(patron)
            match = regex.match(code, pos)
            if match:
                lexema = match.group(0)
                if tipo not in ["SPACE", "COMMENT"]:
                    resultado.append((tipo, lexema, linea, columna))
                salto = lexema.count("\n")
                if salto > 0:
                    linea += salto
                    columna = 1
                else:
                    columna += len(lexema)
                pos = match.end(0)
                break
        if not match:
            errores.append(f"Error léxico en línea {linea}, columna {columna}: símbolo '{code[pos]}' no permitido")
            pos += 1
            columna += 1
    return resultado, errores
