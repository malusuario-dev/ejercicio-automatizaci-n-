from behave import given, when, then

# Los pasos comunes (Given y When del login) están definidos una sola vez
# en login_steps.py. Este archivo solo contiene las validaciones (Then)
# del escenario de login fallido. No se repite ningún texto de paso.


@then("deberia permanecer en la misma pagina de login")
def step_validar_permanece_en_login(context):
    url_actual = context.login_page.obtener_url_actual()
    assert "/practice-test-login/" in url_actual, (f"La URL obtenida no es la esperada: {url_actual}")


@then('deberia aparecer un mensaje de error "{mensaje_error}"')
def step_validar_mensaje_error(context, mensaje_error):
    mensaje = context.login_page.obtener_mensaje_error()
    assert mensaje_error in mensaje, (
        f"El mensaje de error esperado '{mensaje_error}' no fue encontrado. "
        f"Mensaje obtenido: {mensaje}"
    )
