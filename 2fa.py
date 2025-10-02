import random
import time

usuarios = {"usuario1": "contrasena123"}

def autenticacion():
    print("=== Authentication System ===")
    user = input("Enter your username: ")
    password = input("Enter your password: ")
    if user in usuarios and usuarios[user] == password:
        print("Authentication successful.")
        return True
    else:
        print("Incorrect username or password.")
        return False


def generar_codigo_verificacion():
    return random.randint(100000, 999999)


def verificacion_2fa(codigo_enviado, tiempo_generado):
    ATTEMPT_LIMIT = 3
    EXPIRATION_SECONDS = 60 

    for i in range(ATTEMPT_LIMIT):
  
        tiempo_actual = time.time()
        if tiempo_actual - tiempo_generado > EXPIRATION_SECONDS:
            print("Verification code has expired. Access denied.")
            return False

        try:
            print(f"You have {ATTEMPT_LIMIT - i} attempts left.")
            codigo_usuario = int(input("Enter the verification code: "))
            
            if codigo_usuario == codigo_enviado:
                print("2FA verification successful. Access granted.")
                return True
            else:
                print("Incorrect verification code.")
        
        except ValueError:
            print("Invalid input. Please enter a number.")

    print("You have exceeded the maximum number of attempts. Access denied.")
    return False


if autenticacion():
    codigo_verificacion = generar_codigo_verificacion()
    tiempo_creacion = time.time() 

    print("A verification code has been sent to your email/phone.")
    print(f"(For testing, the code is: {codigo_verificacion} and it will expire in 60 seconds)")
    
    verificacion_2fa(codigo_verificacion, tiempo_creacion)