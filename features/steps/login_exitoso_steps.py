from behave import given, when, then

# Los pasos comunes (Given y When del login) están definidos una sola vez
# en login_steps.py. Este archivo solo contiene las validaciones (Then)
# del escenario de login exitoso.


@then("deberia ser redirigido a la pagina de login exitoso")
def step_validar_url(context):
    url_actual = context.login_page.obtener_url_actual()
    assert "/logged-in-successfully/" in url_actual, (f"La URL obtenida no es la esperada: {url_actual}")


@then("deberia visualizar el mensaje de inicio de sesión exitoso")
def step_validar_mensaje(context):
    mensaje = context.login_page.obtener_mensaje_exito()
    assert ("Congratulations" in mensaje or "Logged In Successfully" in mensaje), (f"No se encontró el mensaje esperado. "f"Mensaje obtenido: {mensaje}")


@then("deberia visualizar el boton de Log out")
def step_validar_logout(context):
    assert context.login_page.boton_logout_visible(), ("El botón Log out no está visible")
