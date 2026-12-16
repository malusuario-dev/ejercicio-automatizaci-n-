Feature: Inicio de sesión

    como usuario
    quiero iniciar sesión
    para acceder correctamente al sistema

    Scenario: Login exitoso con credenciales validas

        Given Estoy en la pagina de inicio de sesión
        When ingreso con el usuario "student"
        And ingreso la contraseña "Password123"
        And doy clic en el boton de Submit
        Then deberia ser redirigido a la pagina de login exitoso
        And deberia visualizar el mensaje de inicio de sesión exitoso
        And deberia visualizar el boton de Log out

    
