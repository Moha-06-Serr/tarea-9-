import tkinter as tk

# ---------- Modelo ----------
class CuerpoCeleste:
    def __init__(self, nombre, tipo, sistema_solar, masa, posicion, velocidad):
        self.nombre = nombre
        self.tipo = tipo
        self.sistema_solar = sistema_solar
        self.masa = masa
        self.posicion = posicion
        self.velocidad = velocidad

    def avanzar_tiempo(self, dt=1):
        x, y = self.posicion
        vx, vy = self.velocidad
        self.posicion = (x + vx * dt, y + vy * dt)

class Planeta(CuerpoCeleste):
    def __init__(self, nombre, sistema_solar, masa, posicion, velocidad, radio_medio, max_satelites, atm_densa):
        super().__init__(nombre, "Planeta", sistema_solar, masa, posicion, velocidad)
        self.radio_medio = radio_medio
        self.max_satelites = max_satelites
        self.atm_densa = atm_densa

class SateliteNatural(CuerpoCeleste):
    def __init__(self, nombre, sistema_solar, masa, posicion, velocidad, cuerpo_orbitado, distancia_media):
        super().__init__(nombre, "Satelite Natural", sistema_solar, masa, posicion, velocidad)
        self.cuerpo_orbitado = cuerpo_orbitado
        self.distancia_media = distancia_media

class Cometa(CuerpoCeleste):
    def __init__(self, nombre, sistema_solar, masa, posicion, velocidad, periodo_orbital, cola_visible=True):
        super().__init__(nombre, "Cometa", sistema_solar, masa, posicion, velocidad)
        self.periodo_orbital = periodo_orbital
        self.cola_visible = cola_visible

class EstructuraEspacial:
    def __init__(self, nombre_mision, agencia, pais_principal, posicion, velocidad, estado):
        self.nombre_mision = nombre_mision
        self.agencia = agencia
        self.pais_principal = pais_principal
        self.posicion = posicion
        self.velocidad = velocidad
        self.estado = estado

    def avanzar_tiempo(self, dt=1):
        x, y = self.posicion
        vx, vy = self.velocidad
        self.posicion = (x + vx*dt, y + vy*dt)

class Cohete(EstructuraEspacial):
    def __init__(self, nombre_mision, agencia, pais_principal, posicion, velocidad, estado, empuje_total, combustible):
        super().__init__(nombre_mision, agencia, pais_principal, posicion, velocidad, estado)
        self.empuje_total = empuje_total
        self.combustible = combustible

    def consumir_combustible(self, cantidad):
        self.combustible -= cantidad
        if self.combustible < 0:
            self.combustible = 0

class SistemaPlanetario:
    def __init__(self, nombre, estrella_principal):
        self.nombre = nombre
        self.estrella_principal = estrella_principal
        self.cuerpos = []

    def agregar_cuerpo(self, cuerpo):
        self.cuerpos.append(cuerpo)

class ConstelacionSatelites:
    def __init__(self, nombre, tipo_orbita):
        self.nombre = nombre
        self.tipo_orbita = tipo_orbita
        self.satelites = []

    def agregar_satelite(self, satelite):
        self.satelites.append(satelite)

# ---------- Crear objetos ----------
tierra = Planeta("Tierra", "Sistema Solar", 5.97e24, (300,300),(0,0),6371,1,True)
luna = SateliteNatural("Luna", "Sistema Solar", 7.35e22,(350,300),(0,1),"Tierra",384)
halley = Cometa("Halley","Sistema Solar",2.2e14,(100,100),(1,0),76,True)

sistema_solar = SistemaPlanetario("Sistema Solar", "Sol")
sistema_solar.agregar_cuerpo(tierra)
sistema_solar.agregar_cuerpo(luna)
sistema_solar.agregar_cuerpo(halley)

cohete1 = Cohete("Ariane 5", "ESA", "Francia",(50,50),(0,2),"En lanzamiento",7600,100)
cohete2 = Cohete("Falcon 9", "SpaceX", "EEUU",(100,50),(2,0),"En lanzamiento",9000,120)

constelacion = ConstelacionSatelites("Red Polar","Órbita polar")
constelacion.agregar_satelite(cohete1)
constelacion.agregar_satelite(cohete2)

# ---------- Tkinter ----------
root = tk.Tk()
root.title("Simulador Espacial V2")

canvas = tk.Canvas(root, width=600, height=600, bg="black")
canvas.grid(row=0,column=0,rowspan=4)

info_text = tk.Text(root, width=40,height=30)
info_text.grid(row=0,column=1,rowspan=4)

# ---------- Dibujar objetos ----------
def dibujar_objetos():
    canvas.delete("all")
    # Cuerpos naturales
    for cuerpo in sistema_solar.cuerpos:
        x,y = cuerpo.posicion
        if isinstance(cuerpo, Planeta):
            canvas.create_oval(x-15,y-15,x+15,y+15,fill="blue")
        elif isinstance(cuerpo, SateliteNatural):
            canvas.create_oval(x-8,y-8,x+8,y+8,fill="gray")
        elif isinstance(cuerpo, Cometa):
            canvas.create_oval(x-6,y-6,x+6,y+6,fill="white")
            if cuerpo.cola_visible:
                vx, vy = cuerpo.velocidad
                canvas.create_line(x, y, x-vx*10, y-vy*10, fill="white")

    # Satélites artificiales / cohetes
    for sat in constelacion.satelites:
        x,y = sat.posicion
        color="red" if sat.estado=="En lanzamiento" else "green"
        canvas.create_polygon(x, y-10, x-8, y+10, x+8, y+10, fill=color)

# ---------- Funciones de simulación ----------
def avanzar_tiempo():
    for cuerpo in sistema_solar.cuerpos:
        cuerpo.avanzar_tiempo()
    for sat in constelacion.satelites:
        sat.avanzar_tiempo()
        if isinstance(sat, Cohete):
            sat.consumir_combustible(1)
            if sat.combustible <=0:
                sat.estado = "Sin combustible"
            elif sat.estado=="En lanzamiento":
                sat.estado="En órbita"
    dibujar_objetos()

animando = False
def animar():
    global animando
    if animando:
        avanzar_tiempo()
        root.after(100, animar)

def toggle_animacion():
    global animando
    animando = not animando
    if animando:
        animar()

def mostrar_info(event):
    info_text.delete(1.0, tk.END)
    x_click, y_click = event.x, event.y
    min_dist = 10000
    obj = None
    for cuerpo in sistema_solar.cuerpos + constelacion.satelites:
        x, y = cuerpo.posicion
        d = ((x-x_click)**2 + (y-y_click)**2)**0.5
        if d<min_dist and d<20:
            min_dist=d
            obj=cuerpo
    if obj:
        for k,v in vars(obj).items():
            info_text.insert(tk.END,f"{k}: {v}\n")

# ---------- Botones ----------
btn_avanzar = tk.Button(root,text="Avanzar un paso",command=avanzar_tiempo)
btn_avanzar.grid(row=0,column=2)

btn_animar = tk.Button(root,text="Iniciar/Detener animación",command=toggle_animacion)
btn_animar.grid(row=1,column=2)

canvas.bind("<Button-1>", mostrar_info)
dibujar_objetos()
root.mainloop()
