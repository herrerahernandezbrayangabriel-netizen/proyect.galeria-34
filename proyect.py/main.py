import flet as ft

def main(page: ft.page):
    page.title="Galeria"
    page.bgcolor=ft.colors.BLACK45
    
    pinturas = 
            "titulo": "la monalisa",
            "autor": "leonardo davinci.",
            "año": 1503,
            "descripcion": "famoso por la enigmatica sonrisa retractada,probablemente lisa geradini",
            "imagen": ""
            
indice_actual[0]

    contenedor=ft.container
        content=ft.column([]),
        width=40,
    height=500,
    bgcolor=ft.colors.BLUE_400,
    alignment=ft.alignment.center,
    padding=20
          

boton_siguiente=ft.ElevatedButton(text="siguiente pintura")

    def mostrar_pintura():
        pintura=pinturas¨[indice_actual[0]]
        contenedor.content=ft.column([])
        ft.Image(src=pintura["imagen"],width=300,height=400,fit=ft.imageFit.CONTAIN),
        ft.Text(pintura["titulo"],size=20,wheight=ft.FontWeigth.BOLD),
        ft.Text(f"Autor: {pintura¨["autor"]}",size=15),
        ft.Text(f"año: {pintura["año"]}",size=16),
        ft.Text(pintura["descripcion"],size=14,italic=True)
        (,aligment=ft.MainAxisAligment.CENTER)
    
    
    If indice_actual[0]==len(pinturas)-1:
        boton siguiente.text="Volver al inicio"
    else:
        boton_siguiente.text="siguiente pintura"
    page.update()
    
    
    def siguiente_click(e):
        indice_actual[0]=(indice_actual[0]+1)%len(pinturas)
        mostrar_pinturas()
        boton_siguiente.on_click=siguiente_click




    page.add
        ft.Container
            content=ft.Column([])
            boton_siguiente
            ,aligment=ft.MainAxisAligment.CENTER,
            horizontal_aligment=ft.CrossAxisAligment.CENTER,
            spacing=30
        
        
        aligment=ft.aligment.center,
        expand=True
        
        
    mostrar_pintura()
    
ft.app(main)

        