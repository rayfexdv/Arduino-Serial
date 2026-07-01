import os
from dotenv import load_dotenv

# Carga las variables desde el archivo .env (si existe)
load_dotenv()

# Configuración de Arduino
SERIAL_PORT = os.getenv("SERIAL_PORT", "COM3")
try:
    BAUD_RATE = int(os.getenv("BAUD_RATE", "9600"))
except ValueError:
    BAUD_RATE = 9600

# Configuración de Supabase
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
TABLE_NAME = os.getenv("TABLE_NAME", "sensor_readings")

def validate_config():
    """
    Valida que las variables de entorno requeridas estén definidas.
    Imprime mensajes de error de ayuda para guiar a los estudiantes.
    """
    errors = []
    
    if not SUPABASE_URL or "your-project-id" in SUPABASE_URL or SUPABASE_URL == "":
        errors.append("SUPABASE_URL no está configurada o contiene el valor de plantilla predeterminado.")
        
    if not SUPABASE_KEY or "your-supabase-anon-or-service-role" in SUPABASE_KEY or SUPABASE_KEY == "":
        errors.append("SUPABASE_KEY no está configurada o contiene el valor de plantilla predeterminado.")
        
    if errors:
        print("\n" + "="*50)
        print(" [ERROR de CONFIGURACIÓN] La configuración de entorno falta o no es válida:")
        for error in errors:
            print(f"  - {error}")
        print("="*50)
        print("\nInstrucciones para estudiantes:")
        print("1. Duplica el archivo '.env.example' y cámbiale el nombre a '.env'.")
        print("2. Abre '.env' e introduce tu SUPABASE_URL y SUPABASE_KEY.")
        print("3. Verifica que tu SERIAL_PORT corresponda al puerto de conexión de tu Arduino.")
        print("="*50 + "\n")
        return False
        
    return True

