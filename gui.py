import tkinter as tk
from tkinter import filedialog, messagebox
from lexer import lexer
from parser_sql import parser
from semantic import semantic
from generator import generar_html, guardar_html

def cargar_sql():
    archivo = filedialog.askopenfilename(filetypes=[("Archivos SQL", "*.sql")])
    if archivo:
        with open(archivo, "r", encoding="utf-8") as f:
            code = f.read()
        entrada_text.delete("1.0", tk.END)
        entrada_text.insert(tk.END, code)

def ejecutar_compilador():
    try:
        code = entrada_text.get("1.0", tk.END)
        tokens, errores_lexicos = lexer(code)
        instrucciones = parser(tokens)
        tablas, registros, errores_semanticos = semantic(tokens)

        salida_text.delete("1.0", tk.END)
        salida_text.insert(tk.END, "🔹 TOKENS:\n" + str(tokens) + "\n\n")
        salida_text.insert(tk.END, "🔹 INSTRUCCIONES:\n" + str(instrucciones) + "\n\n")

        todos_errores = errores_lexicos + errores_semanticos
        if todos_errores:
            salida_text.insert(tk.END, "❌ ERRORES ENCONTRADOS:\n")
            for e in todos_errores:
                salida_text.insert(tk.END, f"- {e}\n")
            messagebox.showerror("Errores", "\n".join(todos_errores))
        else:
            html = generar_html(tablas, registros)
            guardar_html(html)
            salida_text.insert(tk.END, "✅ Archivo HTML generado correctamente.\n")
            messagebox.showinfo("Compilador", "Archivo HTML generado correctamente.")
    except Exception as e:
        salida_text.delete("1.0", tk.END)
        salida_text.insert(tk.END, f"❌ Error inesperado: {str(e)}")
        messagebox.showerror("Error", str(e))

# Interfaz gráfica
ventana = tk.Tk()
ventana.title("Mini Compilador SQL → HTML")

entrada_label = tk.Label(ventana, text="Código SQL:")
entrada_label.pack()
entrada_text = tk.Text(ventana, height=10, width=70)
entrada_text.pack()

btn_cargar = tk.Button(ventana, text="Cargar archivo SQL", command=cargar_sql)
btn_cargar.pack(pady=5)

btn_ejecutar = tk.Button(ventana, text="Ejecutar compilador", command=ejecutar_compilador)
btn_ejecutar.pack(pady=5)

salida_label = tk.Label(ventana, text="Salida del compilador:")
salida_label.pack()
salida_text = tk.Text(ventana, height=15, width=70)
salida_text.pack()

ventana.mainloop()
