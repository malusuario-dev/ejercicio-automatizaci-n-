Feature: Inicio de sesión fallido

    como usuario
    quiero probar la autentificacion de la pagina
    para revisar si el correcto funcionamiento

    Scenario Outline: Login fallido con credenciales invalidas

        Given Estoy en la pagina de inicio de sesión
        When ingreso con el usuario "<usuario>"
        And ingreso la contraseña "<contrasena>"
        And doy clic en el boton de Submit
        Then deberia permanecer en la misma pagina de login
        And deberia aparecer un mensaje de error "<mensaje_error>"

        Examples:
            | usuario        | contrasena   | mensaje_error            |
            | student        | Password     | Your password is invalid! |
            | usuario_falso  | Password123  | Your username is invalid! |
