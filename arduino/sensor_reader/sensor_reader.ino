
// Lector de Sensor - Sketch de Arduino
// Lee la entrada analógica del pin A0 cada 10 segundos y escribe el valor en el puerto Serial.
//  
//  Este proyecto está diseñado para que los estudiantes aprendan a conectar sensores de Arduino con
//  bases de datos externas (como Supabase) a través de comunicación serial con Python.


// Configuración
const int SENSOR_PIN = A0;          // Pin donde está conectado el sensor analógico (LDR, Potenciómetro, etc.)
const unsigned long DELAY_MS = 10000; // Retraso entre lecturas (10 segundos)
const long BAUD_RATE = 9600;        // Velocidad en baudios para la comunicación serial

void setup() {
  // Inicializar comunicación serial:
  Serial.begin(BAUD_RATE);
  
  // Imprimir un mensaje de depuración al iniciar (el script de Python puede filtrarlo o mostrarlo)
  // Nota: Se recomienda un retraso estándar para permitir que la conexión serial se estabilice
  delay(1000);
}

void loop() {
  // Leer la entrada en el pin analógico A0 (retorna valores de 0 a 1023):
  int sensorValue = analogRead(SENSOR_PIN);
  
  // Enviar el valor del sensor a través del puerto serial, seguido de un salto de línea:
  Serial.println(sensorValue);
  
  // Esperar el período de retraso especificado (10 segundos)
  delay(DELAY_MS);
}

