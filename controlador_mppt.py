# ==========================================================
 # ESTUDIANTE: Juan Andrés Patiño | CÓDIGO: 202037696
 # MATERIA: Lenguajes Interpretados
 # ESCENARIO 5: Controlador de Carga Solar Fotovoltaica - MPPT PHOTOS
 # ==========================================================
 # ------------------------------
 # DICCIONARIO ESTRUCTURADO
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
     registro = mppt_phocos.get(direccion)
     if registro is not None:
         print("\n" + "-" * 45)
         print(f"Dirección: {direccion}")
         print(f"Origen del dato: {registro.get('hardware_source', 'No disponible')}")
         print(f"Valor máximo seguro: {registro.get('max_safe_value', 'No disponible')}")
         estado = "ACTIVO" if registro.get('system_flag', False) else "DESACTIVADO"
         print(f"Estado del sistema: {estado}")
         print("-" * 45)
         return True
     else:
         print(f"\nERROR: La dirección '{direccion}' no se encuentra en el sistema.")
         print("Direcciones disponibles: 0x10, 0x11, 0x15")
         return False
 # ------------------------------
 # MENÚ PRINCIPAL
 # ------------------------------
 def main():
     print("=" * 55)
     print("SISTEMA DE CONSULTA — CONTROLADOR MPPT PHOTOCOS")
     print("=" * 55)
     print("Direcciones disponibles: 0x10 | 0x11 | 0x15")
     print("Escribe 'salir' para finalizar el programa\n")
     while True:
         entrada = input("Ingrese dirección hexadecimal: ").strip().lower()
         # Control de salida del programa
         if entrada.lower() in ['salir', 'exit', 'q']:
             print("\nPrograma finalizado. ¡Hasta pronto!")
             break
         # Validación de entrada vacía
         if not entrada:
             print("Por favor, ingrese una dirección válida.")
             continue
         # Consulta del registro
         consultar_registro(entrada)
 # ------------------------------
 # EJECUCIÓN DEL PROGRAMA
 # ------------------------------
 if __name__ == "__main__":
     main()
   
