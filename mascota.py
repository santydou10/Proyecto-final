# import flet as ft
# import os
# import json

# ARCHIVO_ESTADO = "estado_mascota.txt"

# def main(page: ft.Page):
#     page.title = "🐶 Mi Mascota Virtual"
#     page.vertical_alignment = ft.MainAxisAlignment.CENTER

   
#     def cargar_estado():
#         if os.path.exists(ARCHIVO_ESTADO):
#             with open(ARCHIVO_ESTADO, "r") as f:
#                 try:
#                     datos = json.load(f)
#                     return datos
#                 except:
#                     return {"energia": 50, "felicidad": 50}
#         else:
#             return {"energia": 50, "felicidad": 50}

#     def guardar_estado():
#         with open(ARCHIVO_ESTADO, "w") as f:
#             json.dump({"energia": energia_valor, "felicidad": felicidad_valor}, f)


#     estado_inicial = cargar_estado()
#     energia_valor = estado_inicial["energia"]
#     felicidad_valor = estado_inicial["felicidad"]

#     energia = ft.Text(f"Energía: {energia_valor}", size=20)
#     felicidad = ft.Text(f"Felicidad: {felicidad_valor}", size=20)
#     estado = ft.Text("😺 ¡Hola! Soy tu mascota virtual", size=25)
#     imagen = ft.Image(src="https://cdn-icons-png.flaticon.com/512/616/616408.png", width=180)

#     def actualizar_estado(texto, nueva_imagen):
#         estado.value = texto
#         imagen.src = nueva_imagen
#         energia.value = f"Energía: {energia_valor}"
#         felicidad.value = f"Felicidad: {felicidad_valor}"
#         guardar_estado()
#         page.update()

#     def alimentar(e):
#         nonlocal energia_valor
#         if energia_valor < 100:
#             energia_valor += 10
#             actualizar_estado("🍗 ¡Qué rica comida!", "https://cdn-icons-png.flaticon.com/512/616/616408.png")
#         else:
#             actualizar_estado("😋 Estoy lleno!", "https://cdn-icons-png.flaticon.com/512/616/616554.png")

#     def jugar(e):
#         nonlocal felicidad_valor, energia_valor
#         if energia_valor > 10:
#             felicidad_valor = min(100, felicidad_valor + 15)
#             energia_valor -= 10
#             actualizar_estado("🐾 ¡Qué divertido!", "https://cdn-icons-png.flaticon.com/512/616/616408.png")
#         else:
#             actualizar_estado("🥱 Estoy cansado...", "https://cdn-icons-png.flaticon.com/512/616/616438.png")

#     def dormir(e):
#         nonlocal energia_valor
#         energia_valor = min(100, energia_valor + 25)
#         actualizar_estado("💤 Zzz... descansando", "https://cdn-icons-png.flaticon.com/512/616/616438.png")

#     # Botones
#     btn_alimentar = ft.ElevatedButton("🍖 Alimentar", on_click=alimentar)
#     btn_jugar = ft.ElevatedButton("🎾 Jugar", on_click=jugar)
#     btn_dormir = ft.ElevatedButton("😴 Dormir", on_click=dormir)

#     page.add(
#         ft.Column(
#             [
#                 imagen,
#                 estado,
#                 energia,
#                 felicidad,
#                 ft.Row(
#                     [btn_alimentar, btn_jugar, btn_dormir],
#                     alignment=ft.MainAxisAlignment.CENTER,
#                 ),
#             ],
#             horizontal_alignment=ft.CrossAxisAlignment.CENTER,
#         )
#     )


#     archivo = open("ejemplo_archivo.txt", "w")  
#     archivo.write("Este es un ejemplo de uso de open() y close() en Python.\n")
#     archivo.write("Sirve para escribir o leer archivos manualmente.\n")
#     archivo.close() 

# ft.app(target=main)