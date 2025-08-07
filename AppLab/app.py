# TUTORIAL CON LAYOUTS - PROBANDO IMPORTACIONES
from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.label import MDLabel
from kivy.uix.button import Button as BotonMD
from kivymd.uix.boxlayout import MDBoxLayout



class MiApp(MDApp):
    def build(self):
                
    
        
        # PASO 2: Crear pantalla con fondo rosa
        pantalla_principal = MDScreen(
            md_bg_color=(1, 0.75, 0.8, 1)
        )
        
        # PASO 3: Crear organizador principal vertical
        organizador_principal = MDBoxLayout(
            orientation="vertical",
            spacing="10dp",
            padding="20dp"
        )
        
        # PASO 4: Crear título
        titulo_principal = MDLabel(
            text="MI INVENTARIO",
            halign="center",
            font_size="28sp",
            size_hint_y=0.2  # Ocupa 20% de altura
        )
        
        # PASO 5: Crear sección de botones horizontal
        seccion_botones = MDBoxLayout(
            orientation="horizontal",  # Botones lado a lado
            size_hint_y=0.3,          # Ocupa 30% de altura
            spacing="10dp",           # Espacio entre botones
            padding="10dp"            # Margen alrededor
        )
        
        # PASO 6: Crear los 3 botones
        boton_buscar = BotonMD(
            text="BUSCAR",
            size_hint=(1, 1)  # Ocupa todo el espacio disponible
        )
        
        boton_locker = BotonMD(
            text="LOCKER",
            size_hint=(1, 1)
        )
        
        boton_administrador = BotonMD(
            text="ADMINISTRADOR",
            size_hint=(1, 1)
        )
        
        # PASO 7: Crear sección de textos vertical
        seccion_textos = MDBoxLayout(
            orientation="vertical",
            size_hint_y=0.5,  # Ocupa 50% de altura
            spacing="10dp"
        )
        
        # PASO 8: Crear los 3 textos
        texto_uno = MDLabel(text="ESTOY", halign="center", font_size="20sp")
        texto_dos = MDLabel(text="PROBANDO", halign="center", font_size="20sp")  
        texto_tres = MDLabel(text="LA APP", halign="center", font_size="20sp")
        
        # PASO 9: ARMAR TODO
        # Agregar botones a su sección
        seccion_botones.add_widget(boton_buscar)
        seccion_botones.add_widget(boton_locker)
        seccion_botones.add_widget(boton_administrador)
        
        # Agregar textos a su sección
        seccion_textos.add_widget(texto_uno)
        seccion_textos.add_widget(texto_dos)
        seccion_textos.add_widget(texto_tres)
        
        # Agregar todo al organizador principal
        organizador_principal.add_widget(titulo_principal)    # Arriba
        organizador_principal.add_widget(seccion_botones)     # Medio
        organizador_principal.add_widget(seccion_textos)      # Abajo
        
        # Agregar todo a la pantalla
        pantalla_principal.add_widget(organizador_principal)
        
       
        return pantalla_principal

# EJECUTAR
MiApp().run()