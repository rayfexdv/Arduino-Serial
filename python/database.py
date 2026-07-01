from supabase import create_client, Client
import config

# Instancia global del cliente
_supabase_client: Client = None

def get_supabase_client() -> Client:
    """
    Obtiene o crea la instancia del cliente de Supabase.
    """
    global _supabase_client
    if _supabase_client is None:
        # Asegurar que la configuración sea válida antes de conectar
        if not config.validate_config():
            raise ValueError("Configuración no válida. No se puede inicializar el cliente de Supabase.")
        
        _supabase_client = create_client(config.SUPABASE_URL, config.SUPABASE_KEY)
    return _supabase_client

def insert_reading(value: float) -> bool:
    """
    Inserta una lectura de sensor en la tabla de Supabase configurada.
    
    Argumentos:
        value (float): La lectura del sensor a guardar.
        
    Retorna:
        bool: True si la operación fue exitosa, False en caso contrario.
    """
    try:
        client = get_supabase_client()
        
        # Preparar los datos que coincidan con las columnas de la tabla
        # (id es autogenerado, created_at tiene por defecto la fecha y hora actual en UTC)
        payload = {
            "value": value
        }
        
        # Realizar la operación de inserción
        response = client.table(config.TABLE_NAME).insert(payload).execute()
        
        # En supabase-py, response.data contiene las filas insertadas si la operación fue exitosa
        if response.data:
            inserted_id = response.data[0].get("id", "N/A")
            print(f"[BASE DE DATOS] Lectura guardada: {value} (ID de Registro: {inserted_id})")
            return True
        else:
            print(f"[ADVERTENCIA BD] Inserción enviada, pero no se pudo verificar ningún dato devuelto.")
            return False
            
    except Exception as e:
        print(f"[ERROR DE BD] No se pudo guardar el valor {value} en Supabase. Detalle: {e}")
        return False

