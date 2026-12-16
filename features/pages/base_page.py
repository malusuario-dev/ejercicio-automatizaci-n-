from datetime import datetime
import os
from pages.evidencia import Evidencia
from PIL import Image, ImageDraw

class BasePage:
    def __init__(self, driver):
        # Leemos la URL desde el archivo .env
        self.driver = driver
        self.evidencia = Evidencia(driver)
        self.base_url = os.getenv("BASE_URL")
        print(f"DEBUG: URL cargada desde .env: '{self.base_url}'") 
    
    def _obtener_ruta_screenshot(self, nombre):
        context = self.driver.context
        scenario_name = context.scenario.name.replace(" ", "_")
        base_dir = os.path.abspath(f"screenshots/{scenario_name}")
        os.makedirs(base_dir, exist_ok=True)
        timestamp = datetime.now().strftime("%H%M%S_%f")
        file_name = f"{nombre}_{timestamp}.png".replace(" ", "_")
        return os.path.join(base_dir, file_name)
    
    def _dibujar_recuadro(self, ruta, elemento):
        try:
            location = elemento.location_once_scrolled_into_view
            size = elemento.size
            imagen = Image.open(ruta)
            draw = ImageDraw.Draw(imagen, "RGBA")

            x = int(location["x"])
            y = int(location["y"])
            w = int(size["width"])
            h = int(size["height"])

            # Fondo amarillo transparente
            draw.rectangle(
                [(x, y), (x + w, y + h)],
                fill=(255, 255, 0, 70)
            )

            # Borde rojo grueso
            draw.rectangle(
                [(x, y), (x + w, y + h)],
                outline=(255, 0, 0),
                width=5
            )

            imagen.save(ruta)

        except Exception as e:
            print(f"No fue posible dibujar evidencia: {e}")
            
    def capturar_evidencia(self, elemento, descripcion):
        try:
            ruta = self._obtener_ruta_screenshot(descripcion)
            self.driver.save_screenshot(ruta)
            self._dibujar_recuadro(
                ruta,
                elemento
            )
            self.driver.context.screenshots.append({
                "step": descripcion,
                "path": ruta
            })
            print(f"Evidencia: {ruta}")
        except Exception as e:
            print(e)
  