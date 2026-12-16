import os
from datetime import datetime
from PIL import Image, ImageDraw, ImageFont

class Evidencia:

    def __init__(self, driver):
        self.driver = driver
    
    def obtener_ruta(self, descripcion):

        context = self.driver.context
        scenario = context.scenario.name.replace(" ", "_")
        carpeta = os.path.abspath(f"screenshots/{scenario}")
        os.makedirs(carpeta, exist_ok=True)
        timestamp = datetime.now().strftime("%H%M%S_%f")
        archivo = f"{descripcion}_{timestamp}.png"
        return os.path.join(carpeta, archivo)
    
    def dibujar_recuadro(self, ruta, elemento):
        location = elemento.location_once_scrolled_into_view
        size = elemento.size
        imagen = Image.open(ruta)
        draw = ImageDraw.Draw(
            imagen,
            "RGBA"
        )
        x = int(location["x"])
        y = int(location["y"])
        w = int(size["width"])
        h = int(size["height"])
        draw.rectangle(
            [(x, y), (x+w, y+h)],
            fill=(255,255,0,60)
        )
        draw.rectangle(
            [(x, y), (x+w, y+h)],
            outline=(255,0,0),
            width=5
        )
        imagen.save(ruta)
        
    def capturar(self, elemento, descripcion):
        print(f"Capturando evidencia: {descripcion}")
        try:
            # Ruta donde se almacenará la imagen
            ruta = self.obtener_ruta(descripcion)
            # Capturar pantalla
            self.driver.save_screenshot(ruta)
            # Dibujar el recuadro sobre el elemento
            self.dibujar_recuadro(ruta, elemento)
            # Guardar únicamente la última captura realizada
            # El after_step será quien la agregue al PDF con el nombre del paso
            self.driver.context.ultima_captura = ruta
            print(f"Evidencia creada: {ruta}")
        except Exception as e:
            print(f"Error generando evidencia: {e}")
    
    def capturar_pantalla(self, descripcion):
        """ Captura la pantalla completa sin resaltar ningún elemento. Ideal para Background, login, pantallas iniciales o finales. """
        try:
            ruta = self.obtener_ruta(descripcion)
            self.driver.save_screenshot(ruta)
            context = self.driver.context
            context.ultima_captura = ruta
            print(f"Evidencia creada: {ruta}")
        except Exception as e:
            print(f"Error generando evidencia: {e}")
            
    def capturar_descarga_pdf(self, nombre_pdf):

        try:
            ruta = self.obtener_ruta("Descarga_PDF")
            imagen = Image.new("RGB", (1200, 700), "white")
            draw = ImageDraw.Draw(imagen)
            fuente_titulo = ImageFont.truetype("arial.ttf", 40)
            fuente_texto = ImageFont.truetype("arial.ttf", 28)
            fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            draw.text(
                (50, 80),
                "VALIDACION DE DESCARGA PDF",
                fill="green",
                font=fuente_titulo
            )
            draw.text(
                (50, 180),
                f"Archivo descargado: {nombre_pdf}",
                fill="black",
                font=fuente_texto
            )
            draw.text(
                (50, 260),
                f"Fecha: {fecha}",
                fill="black",
                font=fuente_texto
            )
            draw.text(
                (50, 340),
                f"Ruta: {os.path.abspath('downloads')}",
                fill="black",
                font=fuente_texto
            )
            draw.text(
                (50, 420),
                "Resultado: EXITOSO",
                fill="green",
                font=fuente_texto
            )
            imagen.save(ruta)
            self.driver.context.ultima_captura = ruta
            print(f"Evidencia descarga creada: {ruta}")
        except Exception as e:
            print(f"Error generando evidencia descarga: {e}")
            
    def capturar_descarga_archivo(self, nombre_archivo):
    
            try:
                ruta = self.obtener_ruta_archivo("Descarga_archivo")
                imagen = Image.new("RGB", (1200, 700), "white")
                draw = ImageDraw.Draw(imagen)
                fuente_titulo = ImageFont.truetype("arial.ttf", 40)
                fuente_texto = ImageFont.truetype("arial.ttf", 28)
                fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                draw.text(
                    (50, 80),
                    "VALIDACION DE DESCARGA ARCHIVO",
                    fill="green",
                    font=fuente_titulo
                )
                draw.text(
                    (50, 180),
                    f"Archivo descargado: {nombre_archivo}",
                    fill="black",
                    font=fuente_texto
                )
                draw.text(
                    (50, 260),
                    f"Fecha: {fecha}",
                    fill="black",
                    font=fuente_texto
                )
                draw.text(
                    (50, 340),
                    f"Ruta: {os.path.abspath('downloads')}",
                    fill="black",
                    font=fuente_texto
                )
                draw.text(
                    (50, 420),
                    "Resultado: EXITOSO",
                    fill="green",
                    font=fuente_texto
                )
                imagen.save(ruta)
                self.driver.context.ultima_captura = ruta
                print(f"Evidencia descarga creada: {ruta}")
            except Exception as e:
                print(f"Error generando evidencia descarga: {e}")        