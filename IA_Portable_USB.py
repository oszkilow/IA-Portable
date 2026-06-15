import tkinter as tk
from tkinter import scrolledtext, messagebox
from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()


# 1. Configuración de la API para OpenRouter
# La clave la toma de tu variable de entorno o usa la que pegaste por defecto
api_key = os.getenv("API_KEY")
BASE_URL = "https://openrouter.ai/api/v1"

client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

def enviar_mensaje():
    user_text = entrada.get().strip()
    if not user_text:
        return

    # Mostrar el mensaje del usuario en el chat
    chat_historial.config(state=tk.NORMAL)
    chat_historial.insert(tk.END, f"Tú: {user_text}\n\n")
    entrada.delete(0, tk.END)
    chat_historial.config(state=tk.DISABLED)

    try:
        # Llamada a la IA mediante OpenRouter
        # Usamos un modelo rápido y eficiente
        response = client.chat.completions.create(
            # Cambia solo la línea del modelo a esta:
            model="meta-llama/llama-3.1-8b-instruct",
            messages=[
                {"role": "system", "content": "Eres un tutor experto, amable y detallista. Siempre que el usuario te pida una lista o información, explícala con contexto interesante, datos curiosos y asegúrate de dar respuestas completas y educativas, no solo listas cortas."},
                {"role": "user", "content": user_text}
            ],
            stream=False
        )

        ai_response = response.choices[0].message.content

        # Mostrar la respuesta de la IA
        chat_historial.config(state=tk.NORMAL)
        chat_historial.insert(tk.END, f"IA: {ai_response}\n\n")
        chat_historial.config(state=tk.DISABLED)
        chat_historial.yview(tk.END)

    except Exception as e:
        # Esto imprimirá el error técnico en la consola de IntelliJ
        print(f"DEBUG ERROR DETALLADO: {e}")
        messagebox.showerror("Error de conexión", f"No se pudo conectar al cerebro:\n{e}")

# 2. Configuración de la Ventana Gráfica
ventana = tk.Tk()
ventana.title("IA Portable USB 🚀")
ventana.geometry("600x500")
ventana.configure(bg="#1e1e1e")

# Historial de Chat
chat_historial = scrolledtext.ScrolledText(ventana, wrap=tk.WORD, state=tk.DISABLED, bg="#2d2d2d", fg="#ffffff", font=("Arial", 11))
chat_historial.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Marco inferior para entrada y botón
marco_inferior = tk.Frame(ventana, bg="#1e1e1e")
marco_inferior.pack(padx=10, pady=5, fill=tk.X)

# Campo de texto para escribir
entrada = tk.Entry(marco_inferior, bg="#2d2d2d", fg="#ffffff", insertbackground="white", font=("Arial", 11))
entrada.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=4)
entrada.bind("<Return>", lambda event: enviar_mensaje())

# Botón de enviar
boton_enviar = tk.Button(marco_inferior, text="Enviar", command=enviar_mensaje, bg="#007acc", fg="#ffffff", activebackground="#005999", activeforeground="white")
boton_enviar.pack(side=tk.RIGHT, padx=5)

ventana.mainloop()