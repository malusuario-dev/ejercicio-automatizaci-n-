from behave import given, when
from pages.login_exitoso_page import LoginExitosoPage

# Pasos COMUNES a todos los escenarios de login.
# Behave carga todos los archivos de features/steps/ juntos,
# por lo que cada texto de paso debe estar definido UNA sola vez
# en todo el proyecto.


@given("Estoy en la pagina de inicio de sesión")
def step_abrir_login(context):
    context.login_page = LoginExitosoPage(context.driver)
    context.login_page.abrir()


@when('ingreso con el usuario "{usuario}"')
def step_ingresar_usuario(context, usuario):
    context.login_page.ingresar_usuario(usuario)


@when('ingreso la contraseña "{password}"')
def step_ingresar_password(context, password):
    context.login_page.ingresar_password(password)


@when("doy clic en el boton de Submit")
def step_click_submit(context):
    context.login_page.hacer_click_submit()
