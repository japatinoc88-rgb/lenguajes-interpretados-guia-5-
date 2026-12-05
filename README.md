# lenguajes-interpretados-guia-5-
espacio de integracion desarrollo modulos tarea 5 
git clone <URL-del-repositorio>
cd lenguajes-interpretados-guia-5-
git checkout -b juan-patiño/tarea2-3
# Ejemplo: git checkout -juan-patiño/scripts-control-tarea2-3
python
# ESCENARIO 5: Gestión de Voltaje en
Banco de Baterías de Nodo UNAD
lenguajes interpretados Electronica
juan patiño
voltios = 20.0
chequeo_baterias = True
while chequeo_baterias:
 print(f"\nVoltaje medido: {voltios:.1f}
V")
 if voltios > 30:
 print("PELIGRO: Sobretensión
extrema. Fusible abierto.")
 chequeo_baterias = False
 elif voltios < 21:
 print("Protección: Desconexión de
carga por descarga")
 voltios += 1.0
 elif voltios <= 27.5:
 print("Protección: Sistema operativo
en flotación")
 voltios += 0.2
 else:
 print("Protección: Disipador térmico
activado")
 voltios -= 1.5
  # ESTUDIANTE: Juan Andrés Patiño
 # MATERIA: Lenguajes Interpretativos 202037696 
 # ESCENARIO 5: Controlador de Carga Solar Fotovoltaica - Phocos MPPT
 # PROPÓSITO: Consulta segura de registros usando método .get()
 # ==============================================================
 # ------------------------------
 # DICCIONARIO ESTRUCTURADO CORRECTAMENTE
 # ------------------------------
mppt_phocos = {
     "0x10": {
         "hardware_source": "PV_ARRAY",
         "max_safe_value": 150.0,
         "system_flag": True
     },
     "0x11": {
         "hardware_source": "BATTERY",
         "max_safe_value": 60.0,
         "system_flag": True
     },
     "0x15": {
         "hardware_source": "LOAD_RELAY",
         "max_safe_value": 20.0,
         "system_flag": False
     }
 }
 # ------------------------------
 # FUNCIÓN DE CONSULTA SEGURA
 # ------------------------------
def consultar_registro(direccion):
     """
     Consulta un registro usando el método .get() para evitar errores
     Retorna: Los datos del registro o un mensaje de error
     """
     registro = mppt_phocos.get(direccion)
     
     if registro is not None:
         print("\n" + "─" * 45)
         print(f"📍 Dirección: {direccion}")
         print(f"   Origen del dato:      {registro.get('hardware_source', 'No disponible')}")
         print(f"   Valor máximo seguro:  {registro.get('max_safe_value', 'No disponible')}")
         estado = " ACTIVO" if registro.get('system_flag', False) else "  DESACTIVADO"
         print(f"   Estado del sistema:   {estado}")
         print("─" * 45)
         return True
     else:
         print(f"\n  ERROR: La dirección '{direccion}' no se encuentra en el sistema.")
         print("   Direcciones disponibles: 0x10, 0x11, 0x15")
         return False
 # ------------------------------
 # MENÚ PRINCIPAL
 # ------------------------------
def main():
     print("=" * 55)
     print("   SISTEMA DE CONSULTA — CONTROLADOR MPPT PHOTOCOS")
     print("=" * 55)
     print(" Direcciones disponibles: 0x10 | 0x11 | 0x15")
     print("💡 Escribe 'salir' para finalizar el programa\n")
     
     while True:
         entrada = input(" Ingrese dirección hexadecimal: ").strip().lower()
         
         # Control de salida del programa
         if entrada.lower() in ['salir', 'exit', 'q']:
             print("\n Programa finalizado. ¡Hasta pronto!")
             break
         
         # Validación de entrada vacía
         if not entrada:
             print("  Por favor ingrese una dirección válida.")
             continue
         
         # Consulta del registro
         consultar_registro(entrada)
 # ------------------------------
 # EJECUCIÓN DEL PROGRAMA
 # ------------------------------
if __name__ =="__main__":
