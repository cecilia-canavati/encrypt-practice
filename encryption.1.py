from cryptography.fernet import Fernet

def parte_uno_cifrado():
    print("Inicia Parte 1: Cifrado de Datos")
    # Generar una clave de cifrado
    key = Fernet.generate_key()
    cipher_suite = Fernet(key)
    # Mensaje que deseamos proteger
    mensaje = "Este es un mensaje secreto de usuario"
    # Cifrado del mensaje
    print(f"Mensaje Original: {mensaje}")
    mensaje_cifrado = cipher_suite.encrypt(mensaje.encode())
    print(f"Mensaje Cifrado: {mensaje_cifrado}")

    # Descifrado del mensaje
    mensaje_descifrado = cipher_suite.decrypt(mensaje_cifrado).decode()
    print(f"Mensaje Descifrado: {mensaje_descifrado}")
    

import hashlib
# Contraseña del usuario
def parte_dos_hash():
    print("--- Inicia Parte 2: Generación de Hash ---")
    # Contraseña del usuario
    password = "contraseñaSegura123"
    print(f"Contraseña Original: {password}")
    
    # Generación del hash
    hash_password = hashlib.sha256(password.encode()).hexdigest()
    
    print(f"Hash de la contraseña: {hash_password}")
    print("--- Fin Parte 2 ---")

if __name__ == "__main__":
    parte_uno_cifrado()
    parte_dos_hash()