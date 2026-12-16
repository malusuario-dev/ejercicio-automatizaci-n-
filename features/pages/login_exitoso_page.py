from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from dotenv import load_dotenv
from pages.base_page import BasePage
import os

load_dotenv()

class LoginExitosoPage(BasePage):
    
    # Localizadores 
    CAMPO_USUARIO = (By.ID, "username")
    CAMPO_PASSWORD = (By.ID, "password")
    BOTON_SUBMIT = (By.ID, "submit")

    # Localizadores login exitoso
    MENSAJE_EXITO = (By.TAG_NAME, "h1")
    BOTON_LOGOUT = (By.LINK_TEXT, "Log out")

    # Localizadores login fallido
    MENSAJE_ERROR = (By.ID, "error")
   
   # Funciones de login exitoso
   
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)
        self.base_url = os.getenv("BASE_URL")

        if not self.base_url:
            raise ValueError(
                "No se encontró BASE_URL en el archivo .env"
            )

        
    def abrir(self): 
        self.driver.get(self.base_url) 
        
    def ingresar_usuario(self, usuario): 
        elemento = self.wait.until( EC.visibility_of_element_located( self.CAMPO_USUARIO ) ) 
        elemento.clear() 
        elemento.send_keys(usuario) 
        
    def ingresar_password(self, password): 
        elemento = self.wait.until( EC.visibility_of_element_located( self.CAMPO_PASSWORD ) ) 
        elemento.clear() 
        elemento.send_keys(password) 

    def hacer_click_submit(self): 
        boton = self.wait.until( EC.element_to_be_clickable( self.BOTON_SUBMIT ) ) 
        boton.click() 

    def obtener_url_actual(self): 
        return self.driver.current_url 

    def obtener_mensaje_exito(self):
        elemento = self.wait.until( EC.visibility_of_element_located( self.MENSAJE_EXITO ) )
        return elemento.text

    def obtener_mensaje_error(self):
        elemento = self.wait.until( EC.visibility_of_element_located( self.MENSAJE_ERROR ) )
        return elemento.text

    def boton_logout_visible(self): 
        return self.wait.until( EC.visibility_of_element_located( self.BOTON_LOGOUT )).is_displayed()


