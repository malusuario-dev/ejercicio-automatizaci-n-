
from selenium import webdriver
import os
import time
from datetime import datetime
from selenium.webdriver.edge.options import Options
from reportlab.platypus import SimpleDocTemplate, Image, Paragraph, Spacer, PageBreak
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Table
from reportlab.platypus import TableStyle
from reportlab.platypus import KeepTogether
from reportlab.lib.units import cm
from reportlab.lib.enums import TA_CENTER


def before_scenario(context, Scenario):
    
    # 1. Inicializar lista de screenshots
    context.screenshots = []
    context.step_counter = 0
    
    # Carpeta de descargas del proyecto
    context.download_dir = os.path.join(os.getcwd(), "downloads")
    os.makedirs(context.download_dir, exist_ok=True)
    context.driver = webdriver.Edge(options=get_driver_options())
    
    # Limpiar archivos descargados de ejecuciones anteriores
    for archivo in os.listdir(context.download_dir):
        ruta_archivo = os.path.join(
            context.download_dir,
            archivo
        )
        try:
            if os.path.isfile(ruta_archivo):
                os.remove(ruta_archivo)
                print(f"Archivo eliminado: {archivo}")

        except Exception as e:
            print(
                f"Error eliminando {archivo}: {e}"
            )
                        
    #Linea que permite que desde cualquier método del BasePage se pueda acceder a: screenshots,scenario,usuario_ejecucion
    context.driver.context = context
        

def after_scenario(context, scenario):
    ##context.driver.quit()
    
    """Genera PDF de evidencias y cierra el navegador."""
    
    #Guardar URL del ambiente ejecutado
    try:
        context.url_ejecutada = context.driver.current_url
    except Exception:
        context.url_ejecutada = "No disponible"

    scenario_name = scenario.name.replace(" ", "_")

    # Screenshot final SIEMPRE (muy importante)
    try:
        final_dir = os.path.abspath(f"screenshots/{scenario_name}")
        os.makedirs(final_dir, exist_ok=True)

        final_path = os.path.join(final_dir, "FINAL.png")
        context.driver.save_screenshot(final_path)

        context.screenshots.append({
            "step": "FINAL - Estado del escenario",
            "path": final_path
        })

        print("Screenshot final agregado")

    except Exception as e:
        print(f"No se pudo capturar screenshot final: {str(e)}")

    # Pequeña espera para asegurar escritura de archivos
    time.sleep(1)

    # Generar PDF SOLO con imágenes válidas
    if hasattr(context, 'screenshots') and len(context.screenshots) > 0:

        output_dir = os.path.abspath("evidencias")
        os.makedirs(output_dir, exist_ok=True)

        pdf_path = os.path.join(
            output_dir,
            f"{scenario_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        )

        # Filtrar imágenes existentes
        screenshots_validos = [
            s for s in context.screenshots if os.path.exists(s["path"])
        ]

        print(f"Screenshots válidos: {len(screenshots_validos)}")
        print(f"Generando PDF en: {pdf_path}")

        try:

            generar_pdf_corporativo(
                pdf_path,
                context,
                scenario,
                screenshots_validos
            )

            print("PDF corporativo generado correctamente")
            print(f"{pdf_path}")

        except Exception as e:

            print(f"ERROR generando PDF: {str(e)}")

    # Cierre del navegador
    if hasattr(context, 'driver') and context.driver:
        try:
            print("Cerrando navegador...")
            context.driver.quit()
        except Exception as e:
            # Capturamos el error si el driver ya estaba desconectado
            print(f"Advertencia: El navegador ya estaba cerrado o no responde: {e}")
        finally:
            # Nos aseguramos de limpiar la variable siempre, aunque falle el quit()
            context.driver = None


def after_step(context, step):
    try:
        # Verificar que el navegador esté disponible
        if not hasattr(context, "driver") or context.driver is None:
            return

        # Crear carpeta para las capturas del escenario
        scenario_name = "".join(
            c if c.isalnum() or c in "-_" else "_"
            for c in context.scenario.name
        )

        carpeta = os.path.abspath(
            os.path.join("screenshots", scenario_name)
        )
        os.makedirs(carpeta, exist_ok=True)

        # Numerar los pasos
        if not hasattr(context, "step_counter"):
            context.step_counter = 0

        context.step_counter += 1

        # Construir ruta de la captura
        ruta = os.path.join(
            carpeta,
            f"{context.step_counter:02d}_paso.png"
        )

        # Capturar directamente la pantalla
        guardada = context.driver.save_screenshot(ruta)

        if guardada and os.path.exists(ruta):
            context.screenshots.append({
                "step": f"{step.keyword} {step.name}",
                "path": ruta
            })

            print(
                f"Captura del paso {context.step_counter}: {ruta}"
            )
        else:
            print(f"No se guardó la captura: {step.name}")

    except Exception as e:
        print(f"Error capturando el paso '{step.name}': {e}")
            
def get_driver_options():
    """Configura las opciones del driver centralizadas."""
    edge_options = Options()
    
    # Modo Headless detectado desde variable de entorno
    is_headless = os.getenv('HEADLESS', 'false').lower() == 'true'
    
    print(f"HEADLESS={os.getenv('HEADLESS')}")
    print(f"is_headless={is_headless}")
    
    if is_headless:
        edge_options.add_argument("--headless=new")
        edge_options.add_argument("--disable-gpu")
        edge_options.add_argument("--no-sandbox")
        edge_options.add_argument("--disable-dev-shm-usage")
        edge_options.add_argument("--window-size=1920,1080")
    else:
        edge_options.add_argument("--start-maximized")

    edge_options.add_argument("--disable-blink-features=AutomationControlled")
    edge_options.add_argument("--ignore-certificate-errors")
    edge_options.add_argument("--allow-running-insecure-content")
    edge_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        
    # Carpeta de descargas del proyecto
    download_dir = os.path.join(os.getcwd(), "downloads")
    os.makedirs(download_dir, exist_ok=True)
    
    prefs = {
        "download.default_directory": download_dir,
        "download.prompt_for_download": False,
        "download.directory_upgrade": True,
        "plugins.always_open_pdf_externally": True
    }
    edge_options.add_experimental_option("prefs", prefs)
    return edge_options

# Funcion para documento de evidencias 
def generar_pdf_corporativo(pdf_path, context, scenario, screenshots_validos):
    styles = getSampleStyleSheet()
    elementos = []
    
    styles.add(
        ParagraphStyle(
            name="TituloSeccion",
            parent=styles["Heading1"], ##tipo de estilo
            textColor=colors.black,##Color
            alignment=TA_CENTER ##alineacion
        )
    )
    
    styles.add(
        ParagraphStyle(
            name="TextoNormal",
            parent=styles["Normal"], ##tipo de estilo
            leading=18 ##tamaño
        )
    )

    # =========================
    # PORTADA
    # =========================

    logo_path = os.path.abspath("recursos/logo_empresa_blancoYnegro.png")

    if os.path.exists(logo_path):
        elementos.append(Spacer(1, 180))
        logo = Image(
            logo_path,
            width=9 * cm,
            height=3 * cm
        )
        logo.hAlign = 'CENTER'
        elementos.append(logo)
        elementos.append(Spacer(1, 80))
        elementos.append(
            Paragraph(
                "REPORTE DE EVIDENCIAS DE AUTOMATIZACIÓN",
                styles["Title"]
            )
        )

        elementos.append(Spacer(1, 20))
        
        resultado = str(scenario.status).upper()

        # Texto amigable para mostrar en el PDF
        resultado_texto = {
            "STATUS.PASSED": "Exitoso",
            "STATUS.FAILED": "Fallido",
            "STATUS.FAIL": "Fallido",
            "STATUS.ERROR": "Fallido"
        }.get(resultado, resultado)

        # Color según resultado
        if resultado_texto == "Fallido":
            color_estado = "red"
        else:
            color_estado = "green"

        elementos.append(
            Paragraph(
                f"<b>Escenario:</b> {scenario.name}",
                styles["Heading2"]
            )
        )

        elementos.append(
            Paragraph(
                f"<b>Fecha:</b> {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}",
                styles["Heading2"]
            )
        )

        elementos.append(
            Paragraph(
                f"<b>Ejecutado por:</b> {getattr(context, "usuario_ejecucion", "No especificado")}",
                styles["Heading2"]
            )
        )
        
        elementos.append(
            Paragraph(
                f"<b>Resultado:</b> <font color='{color_estado}'>{resultado_texto}</font>",
                styles["Heading2"]
            )
        )
        
        elementos.append(
            Paragraph(
                f"<b>URL ejecutada:</b> {getattr(context, 'url_ejecutada', 'No disponible')}",
                styles["Heading2"]
            )
        )
        
        elementos.append(Spacer(1, 30))
        
        elementos.append(
            Paragraph(
                "Documento generado automáticamente por Selenium, Behave y Allure.",
                styles["Normal"]
            )
        )

        elementos.append(PageBreak())
        
        # =========================
        # TABLA DE CONTENIDO
        # =========================
        
        elementos.append(
            Paragraph(
                "CONTENIDO",
                styles["TituloSeccion"]
            )
        )
        
        elementos.append(Spacer(1, 30))

        elementos.append(
            Paragraph(
                "1. Información de las pruebas",
                styles["Normal"]
            )
        )

        elementos.append(
            Paragraph(
                "2. Pasos de las pruebas realizadas",
                styles["Normal"]
            )
        )

        elementos.append(PageBreak())

        ##Nombre para información de pruebas
        elementos.append(
            Paragraph(
                "INFORMACIÓN DE LAS PRUEBAS",
                styles["TituloSeccion"]
            )
        )

        # =========================
        # EVIDENCIAS
        # =========================
        
        

        for numero, item in enumerate(screenshots_validos, start=1):
            
            veredicto = (
                "Fallido"
                if resultado_texto == "Fallido"
                else "Aprobado"
            )
            
            captura = Image(
                item["path"],
                width=15*cm, #ancho
                height=8*cm #alto
            )
                        
            datos_paso = [
               [f"Paso {numero}", "Veredicto"],
               [item["step"], veredicto],
               ["Evidencia", ""],
               [captura, ""]
            ]
            
            tabla_paso = Table(
                datos_paso,
                colWidths=[15*cm,4*cm] ##ancho pagina
            )
            
            tabla_paso.setStyle(
                TableStyle([
                    ('GRID',(0,0),(-1,-1),1,colors.black),
                    ('BACKGROUND',(0,0),(-1,0),colors.lightgrey),# Fondo gris paso
                    ('BACKGROUND',(0,2),(1,2),colors.lightgrey), # Fondo gris EVIDENCIA
                    ('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'), #fuente de letra paso
                    ('FONTNAME',(0,2),(1,2),'Helvetica-Bold'), #fuente de letra EVIDENCIA
                    ('SPAN',(0,2),(1,2)), # une las dos columnas en EVIDENCIA
                    ('SPAN',(0,3),(1,3)), # une las dos columnas en la IMAGEN
                    ('ALIGN',(0,2),(1,2),'CENTER'), # Alinea el titulo de Evidencia al centro
                    ('ALIGN',(0,3),(1,3),'CENTER'), # Alinea la imagen al centro
                    ('VALIGN',(0,0),(-1,-1),'MIDDLE')
                ])
            )
            
            elementos.append(
                KeepTogether([
                    tabla_paso,
                    Spacer(1,10)
                ])
            )
            
            elementos.append(
                Spacer(1,20)
            )

        # =========================
        # RESUMEN
        # =========================

        elementos.append(PageBreak())

        elementos.append(
            Paragraph(
                "RESUMEN",
                styles["Title"]
            )
        )

        elementos.append(Spacer(1, 15))

        elementos.append(
            Paragraph(
                f"Total de evidencias: {len(screenshots_validos)}",
                styles["Normal"]
            )
        )

        elementos.append(
            Paragraph(
                f"Resultado final: {resultado_texto}",
                styles["Normal"]
            )
        )

        elementos.append(
            Paragraph(
                "Framework Selenium + Behave + Allure",
                styles["Normal"]
            )
        )
        
        # Definir el template del documento
        doc = SimpleDocTemplate(pdf_path)
        
        # =========================
        # ENCABEZADO Y PIE
        # =========================

        def encabezado_pie(canvas, doc):
            canvas.saveState()
            
            ancho = doc.pagesize[0]
            alto = doc.pagesize[1]

            banner_path = os.path.abspath(
                    "recursos/banner_superior.jpg"
            )

            if os.path.exists(banner_path):
                canvas.drawImage(
                    banner_path,
                    0,              # X
                    alto - 70,      # Y
                    width=ancho,    # ocupa todo el ancho
                    height=70,      # alto del banner
                    mask='auto'
                )

            canvas.setFont("Helvetica", 9)
            canvas.drawString(
                50,
                810,
                "Automatización QA - Evidencia de Ejecución"
            )
            
            # pie
            canvas.setFont("Helvetica", 9)
            canvas.drawString(
                30,
                20,
                f"Reporte: {os.path.basename(pdf_path)} | Página {canvas.getPageNumber()}"
            )
            canvas.restoreState()
                   
        # 4. Construir el documento
        doc.build(
            elementos,
            onFirstPage=encabezado_pie,
            onLaterPages=encabezado_pie
        )
