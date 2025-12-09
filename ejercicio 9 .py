class cuerpo_celeste:
    def __init__(self, nombre,tipo, sistema_solar,masa,posicion, velocidad):
        self.nombre=nombre
        self.tipo=tipo
        self.sistema_solar=sistema_solar
        self.masa=masa
        self.posicion=posicion
        self.velocidad=velocidad

    def avanzar_tiempo(self, dt=1):
        x, y = self.posicion
        vx, vy = self.velocidad
        self.posicion = (x + vx * dt, y + vy * dt)

class Planeta(cuerpo_celeste):
    def __init__(self, nombre, sistema_estelar, masa, posicion, velocidad,
                 radio_medio, max_satelites, atm_densa):

        super().__init__(nombre, "Planeta", sistema_estelar, masa, posicion, velocidad)

        self.radio_medio = radio_medio
        self.max_satelites = max_satelites
        self.atm_densa = atm_densa

class satelite_natural(cuerpo_celeste):
    def __init__(self, nombre, sistema_estelar, masa, posicion, velocidad,cuerpo_orbitado, distancia_media):
        super().__init__(nombre, "Satelite Natural", sistema_estelar, masa, posicion, velocidad)

        self.cuerpo_orbitado = cuerpo_orbitado
        self.distancia_media = distancia_media

class Cometa(cuerpo_celeste):
    def __init__(self, nombre, sistema_estelar, masa, posicion, velocidad,
                 periodo_orbital, cola_visible):

        super().__init__(nombre, "Cometa", sistema_estelar, masa, posicion, velocidad)

        self.periodo_orbital = periodo_orbital
        self.cola_visible = cola_visible

class sistema_propulsion:
    def __init__(self, tipo_combustible, combustible_actual, empuje_max):
        self.tipo_combustible = tipo_combustible
        self.combustible_actual = combustible_actual
        self.empuje_max = empuje_max

    def consumir_combustible(self, cantidad):
        self.combustible_actual -= cantidad
        if self.combustible_actual < 0:
            self.combustible_actual = 0

class sistema_comunicaciones:
    def __init__(self, potencia_max, frecuencias):
        self.potencia_max = potencia_max
        self.frecuencias = frecuencias
        self.operativo = True

    def enviar_mensaje(self, mensage):
        if self.operativo:
            print("Mensaje enviado:", mensage)
        else:
            print("El sistema esta averiado.")

class estructura_espacial:
    def __init__(self, nombre_mision, agencia, pais_principal,
                 posicion, velocidad, estado, centro_control):

        self.nombre_mision = nombre_mision
        self.agencia = agencia
        self.pais_principal = pais_principal
        self.posicion = posicion
        self.velocidad = velocidad
        self.estado = estado
        self.centro_control = centro_control

        self.propulsion = None
        self.comunicaciones = None

    def avanzar_tiempo(self, dt=1):
        x, y = self.posicion
        vx, vy = self.velocidad
        self.posicion = (x + vx * dt, y + vy * dt)

class cohete(estructura_espacial):
    def __init__(self, nombre_mision, agencia, pais_principal, posicion, velocidad, estado,
                 centro_control, empuje_total, capacidad_carga, num_lanzamientos):

        super().__init__(nombre_mision, agencia, pais_principal,
                         posicion, velocidad, estado, centro_control)

        self.empuje_total = empuje_total
        self.capacidad_carga = capacidad_carga
        self.num_lanzamientos = num_lanzamientos

class sistema_planetario:
    def __init__(self, nombre, estrella_principal):
        self.nombre = nombre
        self.estrella_principal = estrella_principal
        self.cuerpos = []

    def agregar_cuerpo(self, cuerpo):
        self.cuerpos.append(cuerpo)



class constelacion_satelites:
    def __init__(self, nombre, tipo_orbita):
        self.nombre = nombre
        self.tipo_orbita = tipo_orbita
        self.satelites = []

    def agregar_satelite(self, satelite):
        self.satelites.append(satelite)

class centro_control:
    def __init__(self, nombre, pais, num_operadores):
        self.nombre = nombre
        self.pais = pais
        self.num_operadores = num_operadores

    def enviar_orden(self, estructura, orden):
        print(f"Centro {self.nombre} -> {estructura.nombre_mision}: {orden}")

    def consultar_estado(self, estructura):
        print(f"{estructura.nombre_mision}: {estructura.estado}")





tierra = Planeta(
    nombre="Tierra",
    sistema_estelar="Sistema Solar",
    masa=5.97e24,
    posicion=(0, 0),
    velocidad=(0, 0),
    radio_medio=6371,
    max_satelites=1,
    atm_densa=True
)

luna = satelite_natural(
    nombre="Luna",
    sistema_estelar="Sistema Solar",
    masa=7.35e22,
    posicion=(0, 384),  
    velocidad=(1, 0),
    cuerpo_orbitado="Tierra",
    distancia_media=384
)

halley = Cometa(
    nombre="Halley",
    sistema_estelar="Sistema Solar",
    masa=2.2e14,
    posicion=(0, -500),
    velocidad=(0, 2),
    periodo_orbital=76,
    cola_visible=True
)


sistema_solar = sistema_planetario("Sistema Solar", "Sol")
sistema_solar.agregar_cuerpo(tierra)
sistema_solar.agregar_cuerpo(luna)
sistema_solar.agregar_cuerpo(halley)


centro_esa = centro_control("ESA Control", "España", 5)

sat_observacion = estructura_espacial(
    nombre_mision="Satélite Observación",
    agencia="ESA",
    pais_principal="España",
    posicion=(100, 200),
    velocidad=(0, 1),
    estado="En lanzamiento",
    centro_control=centro_esa
)

sat_observacion.propulsion = sistema_propulsion("Hidrógeno", 1000, 500)
sat_observacion.comunicaciones = sistema_comunicaciones(100, [1,2,3])

cohete_DAM = cohete(
    nombre_mision="Ariane 5",
    agencia="ESA",
    pais_principal="Francia",
    posicion=(0,0),
    velocidad=(0,2),
    estado="En lanzamiento",
    centro_control=centro_esa,
    empuje_total=7600,
    capacidad_carga=20000,
    num_lanzamientos=12
)
cohete_DAM.propulsion = sistema_propulsion("Queroseno", 5000, 7600)
cohete_DAM.comunicaciones = sistema_comunicaciones(150, [1,2,3])



constelacion = constelacion_satelites("Red Observación Polar", "Órbita polar")
constelacion.agregar_satelite(sat_observacion)
constelacion.agregar_satelite(cohete_DAM) 


print("\n--- Estado inicial ---")
for cuerpo in sistema_solar.cuerpos:
    print(vars(cuerpo))

for sat in constelacion.satelites:
    print(vars(sat))
    if sat.propulsion:
        print("Propulsión:", vars(sat.propulsion))
    if sat.comunicaciones:
        print("Comunicaciones:", vars(sat.comunicaciones))


for cuerpo in sistema_solar.cuerpos:
    cuerpo.avanzar_tiempo()
for sat in constelacion.satelites:
    sat.avanzar_tiempo()


cohete_DAM.propulsion.consumir_combustible(1000)


sat_observacion.estado = "En órbita"

# ----------------- Estado final -----------------

print("\n--- Estado final ---")
for cuerpo in sistema_solar.cuerpos:
    print(vars(cuerpo))

for sat in constelacion.satelites:
    print(vars(sat))
    if sat.propulsion:
        print("Propulsión:", vars(sat.propulsion))
    if sat.comunicaciones:
        print("Comunicaciones:", vars(sat.comunicaciones))

# ----------------- Centro de control -----------------

centro_esa.consultar_estado(cohete_DAM)
centro_esa.enviar_orden(sat_observacion, "Iniciar observaciones")
