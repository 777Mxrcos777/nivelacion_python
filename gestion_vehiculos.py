from abc import ABC, abstractmethod
from datetime import datetime

class Vehiculo(ABC):
    """Clase abstracta que define la base para cualquier vehículo"""
    
    def __init__(self, marca: str, modelo: str, anio: int, velocidad_maxima: float):
        self.marca = marca
        self.modelo = modelo
        self.anio = anio
        self.velocidad_maxima = velocidad_maxima
    
    @abstractmethod
    def mover(self, distancia_km: float) -> str:
        """Método abstracto para desplazar el vehículo"""
        pass
    
    @abstractmethod
    def __str__(self):
        """Método abstracto para representar el vehículo como string"""
        pass

class NavegacionGPS:
    """Clase que aporta capacidades de navegación y geolocalización al vehículo"""
    
    def __init__(self, tiene_gps: bool, sistema_maps: str, tiene_trafico_real: bool):
        self.tiene_gps = tiene_gps
        self.sistema_maps = sistema_maps    # ej: "Google Maps", "Waze", "TomTom"
        self.tiene_trafico_real = tiene_trafico_real
        self.__ubicacion_actual = "Desconocida"  # atributo privado de esta clase
    
    def calcular_ruta(self, origen: str, destino: str) -> str:
        if not self.tiene_gps:
            return "No se puede calcular ruta: el vehículo no tiene GPS"
        
        ruta = f"Calculando ruta desde '{origen}' hasta '{destino}' usando {self.sistema_maps}"
        if self.tiene_trafico_real:
            ruta += " con monitoreo de tráfico en tiempo real"
        return ruta
    
    def obtener_ubicacion(self) -> str:
        return f"Ubicación actual: {self.__ubicacion_actual}"
    
    def actualizar_ubicacion(self, nueva_ubicacion: str):
        self.__ubicacion_actual = nueva_ubicacion
        return f"📍 Ubicación actualizada a: {nueva_ubicacion}"
    
    def info_gps(self) -> str:
        gps_status = "Sí" if self.tiene_gps else "No"
        trafico_status = "Sí" if self.tiene_trafico_real else "No"
        return f"GPS: {gps_status} | Maps: {self.sistema_maps} | Tráfico real: {trafico_status}"


class RegistroMantenimiento:
    """Clase que aporta capacidades de registro y seguimiento de mantenimiento"""
    
    def __init__(self, kilometraje_inicial: float):
        self.kilometraje_total = kilometraje_inicial
        self.__ultimo_mantenimiento_km = kilometraje_inicial
        self.__mantenimientos_realizados = []  # Lista privada de registros
    
    def registrar_mantenimiento(self, tipo: str, costo: float, kilometraje_actual: float):
        """Registra un mantenimiento realizado"""
        registro = {
            'fecha': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'tipo': tipo,
            'costo': costo,
            'kilometraje': kilometraje_actual
        }
        self.__mantenimientos_realizados.append(registro)
        self.__ultimo_mantenimiento_km = kilometraje_actual
        return f"✅ Mantenimiento '{tipo}' registrado en km {kilometraje_actual}"
    
    def kilometros_desde_ultimo_mantenimiento(self, kilometraje_actual: float) -> float:
        """Calcula cuántos km se han recorrido desde el último mantenimiento"""
        return kilometraje_actual - self.__ultimo_mantenimiento_km
    
    def necesita_mantenimiento(self, kilometraje_actual: float, intervalo_km: float = 5000) -> bool:
        """Verifica si el vehículo necesita mantenimiento basado en el intervalo"""
        km_desde_ultimo = self.kilometros_desde_ultimo_mantenimiento(kilometraje_actual)
        return km_desde_ultimo >= intervalo_km
    
    def resumen_mantenimientos(self) -> str:
        if not self.__mantenimientos_realizados:
            return "No hay mantenimientos registrados"
        
        resumen = "📋 Historial de mantenimientos:\n"
        for i, m in enumerate(self.__mantenimientos_realizados, 1):
            resumen += f"  {i}. {m['fecha']} - {m['tipo']} (km: {m['kilometraje']}) - ${m['costo']:,.2f}\n"
        return resumen
    
    def actualizar_kilometraje(self, nuevo_kilometraje: float):
        """Actualiza el kilometraje total"""
        self.kilometraje_total = nuevo_kilometraje

class VehiculoAutonomo(Vehiculo, NavegacionGPS, RegistroMantenimiento):
    """
    Clase que representa un vehículo autónomo (sin conductor).
    Hereda de Vehiculo (abstracta), NavegacionGPS y RegistroMantenimiento.
    Aplica encapsulamiento con atributos privados.
    """
    
    def __init__(self, marca: str, modelo: str, anio: int, velocidad_maxima: float,
                 tiene_gps: bool, sistema_maps: str, tiene_trafico_real: bool,
                 kilometraje_inicial: float,
                 nivel_autonomia: int, capacidad_bateria_kwh: float):
        # Inicializar clase abstracta
        Vehiculo.__init__(self, marca, modelo, anio, velocidad_maxima)
        # Inicializar clases adicionales
        NavegacionGPS.__init__(self, tiene_gps, sistema_maps, tiene_trafico_real)
        RegistroMantenimiento.__init__(self, kilometraje_inicial)
        
        # Atributos PRIVADOS (encapsulamiento)
        self.__nivel_autonomia = nivel_autonomia          # Nivel 1-5 de autonomía
        self.__capacidad_bateria_kwh = capacidad_bateria_kwh
        self.__bateria_actual_porcentaje = 100.0          # Batería al 100% inicial
        self.__esta_conducido = False                      # Estado de conducción autónoma activa
    
    # Implementación de métodos abstractos
    def mover(self, distancia_km: float) -> str:
        """Desplaza el vehículo la distancia especificada"""
        if distancia_km <= 0:
            return "❌ La distancia debe ser mayor a 0 km"
        
        # Calcular consumo de batería (aprox 0.2 kWh por km)
        consumo_estimado = distancia_km * 0.2
        consumo_porcentaje = (consumo_estimado / self.__capacidad_bateria_kwh) * 100
        
        if consumo_porcentaje > self.__bateria_actual_porcentaje:
            return f"⚠️ Batería insuficiente para recorrer {distancia_km} km. Carga necesaria: {consumo_porcentaje:.1f}%"
        
        # Actualizar estado
        self.__bateria_actual_porcentaje -= consumo_porcentaje
        nuevo_kilometraje = self.kilometraje_total + distancia_km
        self.actualizar_kilometraje(nuevo_kilometraje)
        self.__esta_conducido = True
        
        # Actualizar ubicación simulada (usando el GPS)
        ubicacion_simulada = f"Km {nuevo_kilometraje:.1f} de la ruta"
        self.actualizar_ubicacion(ubicacion_simulada)
        
        # Verificar si necesita mantenimiento
        necesita_mant = self.necesita_mantenimiento(nuevo_kilometraje)
        msg_mant = " ⚠️ ¡El vehículo necesita mantenimiento!" if necesita_mant else ""
        
        return (f"🚗 {self.marca} {self.modelo} recorrió {distancia_km} km. "
                f"Batería restante: {self.__bateria_actual_porcentaje:.1f}%. "
                f"Kilometraje total: {nuevo_kilometraje:.1f} km.{msg_mant}")
    
    def __str__(self):
        estado_conduccion = "ACTIVADA" if self.__esta_conducido else "INACTIVA"
        return (f"🚙 VEHÍCULO AUTÓNOMO: {self.marca} {self.modelo} ({self.anio})\n"
                f"   ⚡ Capacidad batería: {self.__capacidad_bateria_kwh} kWh | "
                f"Carga actual: {self.__bateria_actual_porcentaje:.1f}%\n"
                f"   🤖 Nivel de autonomía: {self.__nivel_autonomia}/5 | "
                f"Conducción autónoma: {estado_conduccion}\n"
                f"   📍 {self.info_gps()}\n"
                f"   📊 Kilometraje total: {self.kilometraje_total:.1f} km\n"
                f"   🏁 Velocidad máxima: {self.velocidad_maxima} km/h\n"
                f"   {self.obtener_ubicacion()}")
    
    # PROPIEDADES (getters y setters con validación)
    @property
    def nivel_autonomia(self):
        """Getter para nivel de autonomía"""
        return self.__nivel_autonomia
    
    @nivel_autonomia.setter
    def nivel_autonomia(self, valor):
        """Setter con validación: nivel de autonomía debe ser entre 1 y 5"""
        if not isinstance(valor, int):
            raise ValueError("El nivel de autonomía debe ser un número entero")
        if valor < 1 or valor > 5:
            raise ValueError("El nivel de autonomía debe estar entre 1 y 5")
        self.__nivel_autonomia = valor
        print(f"🔄 Nivel de autonomía actualizado a {valor}/5")
    
    @property
    def capacidad_bateria_kwh(self):
        """Getter para capacidad de batería"""
        return self.__capacidad_bateria_kwh
    
    @capacidad_bateria_kwh.setter
    def capacidad_bateria_kwh(self, valor):
        """Setter con validación: capacidad debe ser positiva y dentro de rango realista"""
        if valor <= 0:
            raise ValueError("La capacidad de la batería debe ser mayor a 0 kWh")
        if valor < 10:
            raise ValueError("La capacidad mínima de batería para un vehículo autónomo es 10 kWh")
        if valor > 200:
            raise ValueError("La capacidad de batería no puede superar 200 kWh")
        self.__capacidad_bateria_kwh = valor
        print(f"🔄 Capacidad de batería actualizada a {valor} kWh")
    
    @property
    def bateria_actual_porcentaje(self):
        """Getter de solo lectura para el porcentaje de batería actual"""
        return self.__bateria_actual_porcentaje
    
    def cargar_bateria(self, porcentaje_a_cargar: float) -> str:
        """Método para cargar la batería con validación interna"""
        if porcentaje_a_cargar <= 0:
            return "❌ El porcentaje a cargar debe ser positivo"
        
        nueva_carga = self.__bateria_actual_porcentaje + porcentaje_a_cargar
        if nueva_carga > 100:
            nueva_carga = 100
            self.__bateria_actual_porcentaje = 100
            return f"🔋 Batería completamente cargada al 100%"
        
        self.__bateria_actual_porcentaje = nueva_carga
        return f"🔋 Batería cargada. Nivel actual: {self.__bateria_actual_porcentaje:.1f}%"
    
    def realizar_mantenimiento(self, tipo: str, costo: float):
        """Realiza mantenimiento y lo registra"""
        resultado = self.registrar_mantenimiento(tipo, costo, self.kilometraje_total)
        print(resultado)

if __name__ == "__main__":
    print("=" * 80)
    print(" 🚗🚙 DEMOSTRACIÓN DE GESTIÓN DE VEHÍCULOS - HERENCIA MÚLTIPLE Y ENCAPSULAMIENTO")
    print("=" * 80)

    print("\n🔹 INSTANCIACIÓN DE 3 VEHÍCULOS AUTÓNOMOS:\n")
    
    vehiculo1 = VehiculoAutonomo(
        marca="Tesla", modelo="CyberTruck", anio=2024, velocidad_maxima=210,
        tiene_gps=True, sistema_maps="Tesla Maps", tiene_trafico_real=True,
        kilometraje_inicial=1500, nivel_autonomia=4, capacidad_bateria_kwh=123
    )
    
    vehiculo2 = VehiculoAutonomo(
        marca="Waymo", modelo="Viajero", anio=2023, velocidad_maxima=130,
        tiene_gps=True, sistema_maps="Google Maps", tiene_trafico_real=True,
        kilometraje_inicial=8500, nivel_autonomia=5, capacidad_bateria_kwh=95
    )
    
    vehiculo3 = VehiculoAutonomo(
        marca="Nio", modelo="ET7", anio=2025, velocidad_maxima=200,
        tiene_gps=False, sistema_maps="Nio Navi", tiene_trafico_real=False,
        kilometraje_inicial=320, nivel_autonomia=3, capacidad_bateria_kwh=150
    )
    
    # Demostrar polimorfismo ejecutando métodos obligatorios
    print("\n🔹 POLIMORFISMO - Métodos abstractos (mover y __str__):\n")
    
    for i, vehiculo in enumerate([vehiculo1, vehiculo2, vehiculo3], 1):
        print(f"{'='*40} VEHÍCULO {i} {'='*40}")
        print(vehiculo)                     # __str__ implementado
        print("\n🔄 Ejecutando desplazamiento:")
        print(vehiculo.mover(120))          # método abstracto mover()
        print()
    
    # Demostrar encapsulamiento: lectura y modificación con validación
    print("\n" + "="*80)
    print("🔹 DEMOSTRACIÓN DE ENCAPSULAMIENTO")
    print("="*80)
    
    # Usar el primer vehículo para las pruebas
    print(f"\n📌 Vehículo 1 (Tesla CyberTruck) - Nivel autonomía actual: {vehiculo1.nivel_autonomia} (lectura vía getter)")
    
    print("\n🔄 Intentando modificar nivel de autonomía a 5 (válido):")
    vehiculo1.nivel_autonomia = 5
    print(f"   Nuevo nivel de autonomía: {vehiculo1.nivel_autonomia}")
    
    print("\n❌ Intentando modificar nivel de autonomía a 6 (inválido - fuera de rango):")
    try:
        vehiculo1.nivel_autonomia = 6
    except ValueError as e:
        print(f"   Error capturado: {e}")
    
    print("\n❌ Intentando modificar nivel de autonomía a 'alto' (inválido - tipo incorrecto):")
    try:
        vehiculo1.nivel_autonomia = "alto"
    except ValueError as e:
        print(f"   Error capturado: {e}")
    
    print("\n🔋 Probando modificación de capacidad de batería:")
    print(f"   Capacidad actual: {vehiculo1.capacidad_bateria_kwh} kWh")
    
    print("\n🔄 Intentando modificar capacidad a 150 kWh (válido):")
    vehiculo1.capacidad_bateria_kwh = 150
    print(f"   Nueva capacidad: {vehiculo1.capacidad_bateria_kwh} kWh")
    
    print("\n❌ Intentando modificar capacidad a 5 kWh (inválido - muy baja):")
    try:
        vehiculo1.capacidad_bateria_kwh = 5
    except ValueError as e:
        print(f"   Error capturado: {e}")
    
    # Demostrar que los atributos privados no se pueden acceder directamente
    print("\n🔹 COMPROBACIÓN DE PRIVACIDAD:")
    try:
        print(vehiculo1.__nivel_autonomia)  # Esto lanzará AttributeError
    except AttributeError:
        print("   ✅ No se puede acceder directamente a '__nivel_autonomia' (atributo privado)")
    
    print("\n✅ Acceso correcto mediante getter:")
    print(f"   Nivel autonomía: {vehiculo1.nivel_autonomia}")
    
    # Demostrar funcionalidades adicionales
    print("\n" + "="*80)
    print("🔹 FUNCIONALIDADES ADICIONALES DEMOSTRADAS")
    print("="*80)
    
    print("\n🔄 Demostrando registro de mantenimiento:")
    print(vehiculo1.realizar_mantenimiento("Cambio de aceite y filtros", 250.00))
    print(vehiculo1.realizar_mantenimiento("Revisión de frenos", 180.50))
    
    print("\n📋 Resumen de mantenimientos:")
    print(vehiculo1.resumen_mantenimientos())
    
    print("\n🔋 Demostrando carga de batería:")
    print(f"   Batería actual: {vehiculo1.bateria_actual_porcentaje:.1f}%")
    print(vehiculo1.cargar_bateria(30))
    
    print("\n🔄 Demostrando navegación GPS:")
    print(vehiculo1.calcular_ruta("Bogotá", "Medellín"))
    
    print("\n" + "="*80)
    print("🏁 FIN DE LA DEMOSTRACIÓN")
    print("="*80)