import sys
import time
import argparse
import serial
import config
import database

def run_mock_loop():
    """
    Simula la transmisión de datos de Arduino cada 10 segundos.
    Excelente para probar la configuración de Supabase sin necesidad de hardware físico.
    """
    import random
    print("\n" + "="*50)
    print(" [MODO SIMULACIÓN] Iniciando bucle simulado del sensor.")
    print(" No se requiere un Arduino físico para este modo.")
    print(" Presione Ctrl+C para detener.")
    print("="*50 + "\n")
    
    while True:
        try:
            # Generar un valor analógico simulado entre 200 y 800 (similar a un sensor analógico)
            mock_value = random.randint(200, 800)
            print(f"[SENSOR SIMULADO] Lectura generada: {mock_value}")
            
            # Enviar a Supabase
            database.insert_reading(mock_value)
            
            # Esperar 10 segundos (como se especifica en los requisitos)
            time.sleep(10)
        except KeyboardInterrupt:
            print("\n[INFO] Simulación detenida por el usuario.")
            break
        except Exception as e:
            print(f"[ERROR] El bucle de simulación experimentó un error: {e}")
            time.sleep(5)

def run_serial_loop():
    """
    Se conecta al Arduino a través de PySerial y envía las lecturas entrantes a Supabase.
    """
    print("\n" + "="*50)
    print(f" Conectando al Arduino en el puerto '{config.SERIAL_PORT}'")
    print(f" Velocidad (Baud rate): {config.BAUD_RATE}")
    print("="*50)
    
    try:
        # Inicializar comunicación serial. El tiempo de espera (timeout) de 1s evita que readline() se bloquee
        ser = serial.Serial(config.SERIAL_PORT, config.BAUD_RATE, timeout=1)
        # Limpiar los bytes basura iniciales en el búfer de entrada
        ser.reset_input_buffer()
        print("[ÉXITO] ¡Conexión establecida! Escuchando datos del sensor...")
        print("Presione Ctrl+C para terminar el programa.\n")
    except serial.SerialException as e:
        print(f"\n[ERROR DE CONEXIÓN SERIAL] No se pudo abrir el puerto '{config.SERIAL_PORT}'.")
        print("\nPor favor verifique lo siguiente:")
        print(" 1. ¿Está conectado el Arduino a su computadora?")
        print(f" 2. ¿Es correcto el puerto serial en su archivo '.env' ('{config.SERIAL_PORT}')?")
        print(" 3. ¿Está abierto el Monitor Serial de Arduino (en Arduino IDE)? Si es así, ciérrelo.")
        print("\n💡 CONSEJO: Puede probar la conexión a la base de datos sin hardware ejecutando:")
        print("   python main.py --mock\n")
        sys.exit(1)

    while True:
        try:
            # Verificar si hay datos esperando en el búfer serial
            if ser.in_waiting > 0:
                # Leer línea del puerto serial
                raw_line = ser.readline()
                
                # Decodificar bytes a cadena UTF-8 e ignorar espacios en blanco finales (\r\n)
                line = raw_line.decode('utf-8', errors='ignore').strip()
                
                if not line:
                    continue
                
                print(f"[SERIAL SIN PROCESAR] Línea recibida: '{line}'")
                
                # Intentar interpretar la línea como una lectura numérica
                try:
                    sensor_value = float(line)
                    print(f"[PROCESADO] Valor: {sensor_value}")
                    
                    # Persistir lectura en la base de datos de Supabase
                    database.insert_reading(sensor_value)
                    
                except ValueError:
                    # Si no se puede procesar, podría ser un mensaje impreso o de depuración de Arduino setup()
                    print(f"[MENSAJE DE DEPURACIÓN SERIAL] {line}")
            
            # Prevenir uso alto de CPU introduciendo una pequeña pausa
            time.sleep(0.05)
            
        except KeyboardInterrupt:
            print("\n[INFO] Terminando conexión...")
            break
        except Exception as e:
            print(f"[ERROR] Error durante la ejecución del bucle serial: {e}")
            time.sleep(2)
            
    # Cerrar el puerto serial al salir
    if 'ser' in locals() and ser.is_open:
        ser.close()
        print("[INFO] Puerto cerrado. Aplicación finalizada.")

def main():
    # Configurar argumentos de línea de comandos (CLI)
    parser = argparse.ArgumentParser(description="Cliente de conexión serial de Arduino a Supabase.")
    parser.add_argument(
        "--mock", 
        action="store_true", 
        help="Ejecutar en modo simulación generando lecturas de prueba cada 10 segundos."
    )
    args = parser.parse_args()
    
    # 1. Validar la configuración del entorno
    if not config.validate_config():
        sys.exit(1)
        
    # 2. Seleccionar modo
    if args.mock:
        run_mock_loop()
    else:
        run_serial_loop()

if __name__ == "__main__":
    main()

