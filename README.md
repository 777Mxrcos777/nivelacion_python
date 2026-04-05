# Actividad Final Corte #1 - POO en Python 
 
## Analog¡a elegida 
**Gestion de Vehiculos** - especificamente un **Vehiculo Autonomo**. 
 
### Componentes: 
- **Clase abstracta** `Vehiculo`: define marca, modelo, ano, velocidad maxima y metodos abstractos `mover()` y `__str__`. 
- **Clase adicional** `NavegacionGPS`: capacidades de navegacion, calculo de rutas y geolocalizacion. 
- **Clase adicional** `RegistroMantenimiento`: seguimiento de kilometraje, mantenimientos y alertas. 
- **Clase final** `VehiculoAutonomo`: hereda de las tres anteriores, aplica encapsulamiento con `@property`. 
 
## Requisitos 
- Python 3.6 o superior (uso de `abc`, `@property` y `datetime`) 
 
## Ejecucion 
```bash 
python gestion_vehiculos.py 
``` 
