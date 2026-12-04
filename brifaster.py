#INICIO DE LA APP

import os
import random
import threading
import time

import flet as ft

# ---------- Compatibilidad entre versiones de Flet ----------
def crear_borde(ancho, color):
    if hasattr(ft, "Border") and hasattr(ft.Border, "all"):
        return ft.Border.all(ancho, color)
    return ft.border.all(ancho, color)


def ajuste_cubrir():
    if hasattr(ft, "BoxFit"):
        return ft.BoxFit.COVER
    return ft.ImageFit.COVER


def ajuste_contener():
    if hasattr(ft, "BoxFit"):
        return ft.BoxFit.CONTAIN
    return ft.ImageFit.CONTAIN


BotonBase = ft.Button if hasattr(ft, "Button") else ft.ElevatedButton

CARPETA = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(CARPETA, "assets")

# ---------- Fondos de imagen ----------
# Pon tus imágenes dentro de la carpeta "assets" (junto a este archivo) con estos nombres:
#   fondo_inicio.png, fondo_carga.png, fondo_preguntas.png, fondo_resultado.png
# Si solo tienes UNA imagen, llámala fondo.png y se usará en todas las pantallas.
# También sirven .jpg, .jpeg y .webp.
def buscar_fondo(pantalla):
    for nombre in (f"fondo_{pantalla}", "fondo"):
        for extension in (".png", ".jpg", ".jpeg", ".webp"):
            if os.path.exists(os.path.join(ASSETS, nombre + extension)):
                return "/" + nombre + extension
    return None


# ---------- Colores (cámbialos si tu fondo los hace difíciles de leer) ----------
# Qué tanto se opaca la imagen de fondo. Las 2 primeras letras son la transparencia:
# "00" = sin oscurecer, "40" = poquito, "66" = medio, "99" = bastante, "CC" = casi negro
VELO_FONDO = "#59000000"

# Pantalla de preguntas (las tarjetas)
ESPACIO_SUPERIOR_PREGUNTAS = 110   # sube o baja todo el contenido (más grande = más abajo)
ALTO_TARJETA = 140                 # alto de cada cuadrito de opciones (antes 115). Máximo recomendado: 170
ALTO_PREGUNTAS = 1250              # tamaño de la imagen de fondo: NO lo cambies, o se estira

# Pantalla de resultado (el pergamino): ajusta estos números si el texto no cae bien en tu imagen
ESPACIO_SUPERIOR_RESULTADO = 230   # sube o baja el texto (más grande = más abajo)
ESPACIO_INFERIOR_RESULTADO = 100   # espacio libre al final, para no tapar el borde de abajo
ALTO_RESULTADO = 1250              # tamaño de la imagen de fondo: NO lo cambies, o se estira

FONDO = "#12051f"
FONDO_CARGA = "#0b0214"
MORADO_OSCURO = "#1e0a3c"
MORADO = "#7b2cbf"
MORADO_CLARO = "#c77dff"
LILA = "#e0aaff"
ROSA = "#b5179e"
PERGAMINO = "#f3e2b3"
TINTA = "#4a2c0a"

# ---------- Datos ----------
MOTIVOS = [
    ("📚", "Escuela"),
    ("💼", "Trabajo"),
    ("🎓", "Universidad"),
    ("💔", "Cita"),
    ("👨‍👩‍👧‍👦", "Reunión familiar"),
    ("📦", "Entrega de proyecto"),
]
CREDIBILIDAD = [
    ("😇", "Que me crean totalmente"),
    ("🤨", "Que duden un poquito"),
    ("😈", "Voy a vivir peligrosamente"),
]
CREATIVIDAD = [
    ("🌱", "Normalita"),
    ("✨", "Dramática"),
    ("🔥", "Legendaria"),
]

# EXCUSAS[motivo][nivel de creatividad] -> lista de excusas
# Niveles: 0 = Normalita, 1 = Dramática, 2 = Legendaria. Puedes agregar más frases a cualquier lista.
EXCUSAS = {
    "Escuela": [
        ["Se me descompuso la alarma y mi mamá salió temprano, no tuve cómo despertar a tiempo.",
         "Me dolió mucho la cabeza toda la noche y no pude terminar la tarea.",
         "Se me quedó la mochila con el cuaderno en el carro de mi tía.",
         "Mi hermano chiquito rayó mi tarea y no me dio tiempo de repetirla.",
         "Se me acabó la tinta de la impresora justo anoche.",
         "El bus escolar pasó antes de la hora y me dejó."],
        ["Mi perro se comió la tarea, y en su defensa, dice que tenía muy buena ortografía.",
         "Me quedé encerrado en el ascensor y el técnico llegó con una lentitud casi artística.",
         "Derramé un jugo completo sobre el cuaderno y la tinta se fue a vivir a otra página.",
         "Mi grupo de WhatsApp tuvo un malentendido épico y entregué la tarea equivocada.",
         "Me quedé dormido en la sala y desperté creyendo que era sábado.",
         "Mi abuela guardó mi tarea 'en un lugar seguro' y desde entonces nadie la encuentra."],
        ["Una antigua maldición egipcia bloqueó mi productividad mientras alineaba un obelisco con las estrellas.",
         "Un grupo de palomas organizó un golpe de estado en mi balcón y tuve que negociar la paz.",
         "Mi sombra decidió renunciar y tuve que perseguirla por todo el barrio antes de clases.",
         "Un dragón miniatura se comió mi cuaderno y exigió un rescate en galletas.",
         "Un viajero del futuro me advirtió que no entregara la tarea hoy por razones de paradojas.",
         "Un hechizo de mi vecina me convirtió en tortuga y apenas hoy recuperé los dedos para escribir."],
    ],
    "Trabajo": [
        ["Hubo muchísimo tráfico y la app de mapas me mandó por una ruta dudosa.",
         "Se cayó el internet en mi casa justo antes de la reunión.",
         "Mi llave se quedó dentro de la casa y tuve que esperar a que llegara alguien.",
         "Me salió una cita médica de último minuto que no pude mover.",
         "Mi transporte se descompuso a mitad de camino.",
         "Se me acabó la batería del celular y no vi tus mensajes."],
        ["Mi vecino se quedó con mi paquete y mi café a la vez, fue una mañana de crisis logística.",
         "Mi computadora decidió instalar 47 actualizaciones en el peor momento posible.",
         "Mi despertador sonó, pero juro que lo apagué en un sueño muy convincente.",
         "Me quedé atrapado detrás de un desfile que nadie anunció.",
         "Mi gato se sentó sobre el teclado y mandó un correo que prefiero no mencionar.",
         "Cerré mi laptop con la contraseña adentro y tuve que recordar mi vida entera para abrirla."],
        ["Un portal interdimensional se abrió en mi cocina y tuve que esperar a que cerrara.",
         "Mi gato presionó 'enviar' en un correo, borró otro y desde entonces vivo en el caos.",
         "Mi clon malvado fue a trabajar en mi lugar y tuve que detenerlo antes de que ascendiera.",
         "Una nube de mariposas bloqueó mi puerta y no quise molestarlas en plena migración.",
         "Mi café cobró vida y se negó a que saliera de casa sin terminar una negociación.",
         "Un fantasma del edificio me pidió ayuda con un trámite pendiente desde 1892."],
    ],
    "Universidad": [
        ["Se me juntaron tres entregas y el cerebro hizo cortocircuito.",
         "El transporte público decidió tomarse un día libre sin avisarme.",
         "Se me olvidó el cargador y mi laptop murió a mitad del trabajo.",
         "Me equivoqué de salón y llegué cuando ya habían terminado.",
         "Perdí la última versión del archivo y tuve que rehacerla.",
         "Mi compañera de equipo se enfermó y se quedó con la parte que faltaba."],
        ["Mi USB se rindió ante la vida justo cuando guardaba el proyecto final.",
         "Mi compañero de equipo desapareció con la única copia del trabajo.",
         "Se me cayó el café sobre el teclado y mi laptop pasó a mejor vida.",
         "Mi proyecto se guardó en una carpeta tan secreta que ni yo la encuentro.",
         "La biblioteca cerró antes de lo anunciado conmigo adentro buscando un libro.",
         "Mi impresora se negó a cooperar y me miró con desprecio."],
        ["Mi laptop se negó a encender porque 'presintió' un eclipse lunar.",
         "Un hechizo mal pronunciado convirtió mi ensayo en una receta de sopa.",
         "Un profesor del más allá me pidió que revisara el trabajo antes de entregarlo.",
         "Un unicornio me bloqueó el paso porque estaba en contra de mi bibliografía.",
         "Una tormenta de confeti afectó la señal del campus y mi proyecto se subió a otra galaxia.",
         "Mi cerebro se fue de vacaciones sin avisarme y regresó apenas hoy con bronceado."],
    ],
    "Cita": [
        ["Me quedé sin batería y no pude avisarte que iba tarde.",
         "Se me complicó una cosa de última hora, perdón, de verdad.",
         "No encontraba dónde estacionar y di vueltas como por una hora.",
         "Me confundí con la hora y pensé que era más tarde.",
         "Mi mamá me pidió un favor justo antes de salir.",
         "Me dolió el estómago de los nervios y tuve que descansar un rato."],
        ["Me confundí de restaurante y estuve media hora esperando en el equivocado.",
         "Mi ropa se encogió misteriosamente y tuve que improvisar un outfit.",
         "Un perrito perdido me siguió hasta la puerta y no pude dejarlo solo.",
         "Mi celular entró en modo avión por sí solo y no me di cuenta.",
         "Me tocó cambiarme tres veces porque cada outfit me miraba mal.",
         "Quedé atrapado detrás de un camión de mudanza que parecía tener vida propia."],
        ["Una bruja del vecindario me lanzó un hechizo de impuntualidad por pisar a su gatito.",
         "Fui abducido brevemente, prometo que me trataron muy bien.",
         "Mi reflejo en el espejo me pidió una conversación seria y no pude negarme.",
         "Un cuervo me robó las llaves y lo seguí por tres calles hasta recuperarlas.",
         "Una poción de amor mal preparada me hizo enamorarme del ascensor por veinte minutos.",
         "El destino me paró en seco con una señal de tránsito que solo yo podía ver."],
    ],
    "Reunión familiar": [
        ["Tuve un imprevisto de último minuto, mañana mismo los llamo.",
         "Me sentí mal del estómago y prefiero no contagiar a nadie.",
         "Se me cruzó un trabajo pendiente que no podía dejar para después.",
         "No conseguí quién me llevara y el transporte estaba imposible.",
         "Me quedé dormido de puro cansancio y desperté tarde.",
         "Se me cruzó otro compromiso que había olvidado por completo."],
        ["Se me pinchó una llanta y la grúa vino con la velocidad de una tortuga jubilada.",
         "Mi celular se fue a modo avión y no supe cómo sacarlo.",
         "Me quedé cocinando el postre que iba a llevar y se me quemó por distraerme.",
         "Mi vecino me pidió ayuda con una mudanza y nunca terminaba de salir de su cuarto.",
         "Perdí mi lugar en el estacionamiento y terminé en un barrio que no conocía.",
         "Se me quedó el regalo en otra casa y tuve que devolverme tres veces."],
        ["Mi horóscopo decía claramente que evitara a mis parientes hoy, y no pienso desafiar a Mercurio.",
         "Mi gato negro cruzó la sala tres veces. Era una señal. Me quedé en casa.",
         "Un cometa pasó cerca y mi abuela dijo que era peligroso salir, y le creí.",
         "Un espíritu bromista cambió todos los relojes de mi casa y quedé una hora atrasado.",
         "Me quedé atrapado en un bucle temporal y esta fue la mejor versión del día.",
         "Un gnomo del jardín me citó a una reunión urgente y no podía faltar."],
    ],
    "Entrega de proyecto": [
        ["El archivo no se guardó bien y tuve que rehacer una parte.",
         "Se me fue la luz justo cuando lo estaba terminando.",
         "Me faltó una parte porque mi equipo no me mandó su sección a tiempo.",
         "El archivo era demasiado pesado y la plataforma no lo dejó subir.",
         "Se me confundió la fecha de entrega y creí que era mañana.",
         "Mi computadora se puso lenta y tardé mucho en exportarlo."],
        ["Mi computadora se reinició sola y el autoguardado decidió tomarse vacaciones.",
         "Lo terminé, pero lo guardé en un lugar tan seguro que ni yo lo encuentro.",
         "La plataforma dijo que se subió, pero al revisar estaba vacía, y juro que la vi cargarse.",
         "Mi hermano formateó la computadora creyendo que era la suya.",
         "Mandé el archivo a mi propio correo y se perdió en la bandeja de spam.",
         "La memoria USB que lo guardaba se fue a la lavadora en mi pantalón."],
        ["Un duende de la nube se comió mi archivo como si fuera una galletita.",
         "El proyecto estaba listo, pero un cuervo mensajero se lo llevó para una auditoría mágica.",
         "Una tormenta solar apagó mi computadora justo cuando daba clic en enviar.",
         "Mi proyecto se convirtió en un pergamino antiguo y ahora solo se puede leer con luz de luna.",
         "Una tribu de pingüinos digitales tomó el control de mi nube y exigió un tributo.",
         "El archivo desapareció en el triángulo de las Bermudas del escritorio de mi computadora."],
    ],
}

# Frases finales según el nivel de drama (se eligen al azar)
DRAMA_FRASES = [
    "Sentí que mi vida entera pasaba frente a mis ojos.",
    "Todavía me tiemblan las manos de solo recordarlo.",
    "Lo peor es que nadie me creyó cuando lo conté la primera vez.",
    "Necesito un abrazo y tres días de descanso.",
    "Hasta mi gato me miró con lástima.",
    "Parecía una película, pero sin final feliz.",
    "Juro por mi cuaderno favorito que todo esto es verdad.",
    "Ya no sé si reír o llorar, pero aquí estoy.",
    "Quise avisarte, pero el universo conspiró en mi contra.",
]

# Frases de apertura para drama alto (70 o más)
DRAMA_INICIO = [
    "¡No vas a creer lo que me pasó!",
    "Respira hondo antes de escuchar esto.",
    "Siéntate, porque esto es una tragedia.",
    "Han sido las peores horas de mi vida.",
    "No sé ni por dónde empezar.",
]

# Pasos de la pantalla de carga (sin emojis)
PASOS_CARGA = [
    "mezclando mentiras...",
    "agregando drama...",
    "ajustando credibilidad...",
    "invocando creatividad...",
]

COMENTARIOS_GATO = {
    "alto": ["Excelente excutravesura.", "Mmmm... esta tiene potencial.", "Hasta yo casi me la creo.",
             "Esa merece un premio, humana.", "Perfecta. Ni mis bigotes dudan.",
             "Hasta la persona más estricta te la cree."],
    "medio": ["Mmmm... esta tiene potencial.", "Prepara un plan B, humana.", "Con cara seria podría funcionar.",
              "Funciona si nadie pregunta nada.", "Dila despacio y sin reírte.",
              "Yo la usaría, pero con un poco de suerte."],
    "bajo": ["Ni yo me creo eso.", "Miau... mejor di la verdad.", "Esa excusa huele a pescado podrido.",
             "Ni mi cola se la cree.", "Mejor ni la intentes, humana.", "Yo que tú me quedo callada... y maullando."],
}

# Comentarios del gato en la calculadora, según el veredicto
COMENTARIOS_GATO_RIESGO = {
    "Zona segura": [
        "Miau... eso es pan comido, humana.",
        "Hasta yo dormiría tranquila con ese riesgo.",
        "Ni mis bigotes sospechan nada.",
    ],
    "Riesgo moderado": [
        "Mmmm... yo ensayaría frente al espejo.",
        "Se puede, pero no te rías, humana.",
        "Con cara seria y pocos detalles, podría pasar.",
    ],
    "Zona peligrosa": [
        "Mis bigotes están temblando con esto.",
        "Yo llevaría un plan B bajo la cola.",
        "Esto huele a regaño, humana.",
    ],
    "Mejor di la verdad": [
        "Miau... mejor confiesa y pide perdón.",
        "Ni con nueve vidas te salvas de esta.",
        "Yo que tú me escondería en una caja... o diría la verdad.",
    ],
}

LOGROS = [
    (1, "🏆 Primer engaño"),
    (3, "🏆 Brujita principiante"),
    (6, "🏆 Reina de las excusas"),
    (10, "🏆 Maestra de la excutravesura"),
]


def etiqueta(valor, textos):
    """textos = (bajo, medio, alto)"""
    if valor < 40:
        return textos[0]
    if valor < 70:
        return textos[1]
    return textos[2]


def calcular_riesgo(minutos, estrictez, veces):
    """Calcula el índice de sospecha (0 a 100) sumando tres factores.

    - Retraso:  0.5 puntos por minuto, máximo 40
    - Estrictez de la persona (1 a 10): 3 puntos por nivel, máximo 30
    - Excusas previas con esa persona: 6 puntos por vez, máximo 30
    """
    pts_retraso = min(40, minutos * 0.5)
    pts_estrictez = estrictez * 3
    pts_veces = min(30, veces * 6)
    indice = round(min(100, pts_retraso + pts_estrictez + pts_veces))
    return pts_retraso, pts_estrictez, pts_veces, indice


def veredicto_riesgo(indice):
    """Devuelve (título, detalle, color) según el índice de sospecha."""
    if indice < 25:
        return "Zona segura", "Casi nadie sospecharía. Puedes ir tranquilo.", "#06d6a0"
    if indice < 50:
        return "Riesgo moderado", "Ensaya tu cara seria y no cuentes demasiados detalles.", "#ffd166"
    if indice < 75:
        return "Zona peligrosa", "Lleva evidencia, o al menos un buen plan B.", "#ff9f1c"
    return "Mejor di la verdad", "Esta excusa tiene demasiadas probabilidades de salir mal.", "#ef476f"


def numero(valor):
    """Formatea un número con un decimal como máximo (30.0 se muestra como 30)."""
    return f"{round(valor, 1):g}"


def minuscula_inicial(texto):
    """Pone en minúscula la primera letra del texto (para pegarlo después de un nombre)."""
    for i, letra in enumerate(texto):
        if letra.isalpha():
            return texto[:i] + letra.lower() + texto[i + 1:]
    return texto


def crear_boton(texto, on_click, color=MORADO, alto=55, tamano=18):
    """Función propia: crea un botón con el estilo de la app."""
    return BotonBase(
        content=ft.Text(texto, size=tamano, weight=ft.FontWeight.BOLD, text_align=ft.TextAlign.CENTER),
        on_click=on_click,
        height=alto,
        style=ft.ButtonStyle(bgcolor=color, color="white"),
    )


def main(page: ft.Page):
    page.title = "EXCUSATOR 3000"
    page.bgcolor = FONDO
    page.padding = 0
    page.scroll = ft.ScrollMode.AUTO

    estado = {
        "motivo": None,
        "cred": None,
        "creat": None,
        "excusas_generadas": 0,
        "destinatario": "",
        "drama": 0,        # nivel de drama de 0 a 100 (lo controla el slider)
        "ultima": "",      # última excusa generada, para no repetirla dos veces seguidas
        "calc_minutos": "",    # lo que escribiste en la calculadora de riesgo
        "calc_estrictez": 5,
        "calc_veces": "",
    }
    raiz = ft.Container(bgcolor=FONDO)
    page.add(raiz)

    def ancho_pagina():
        return int(page.width or 900)

    def alto_ventana():
        """Alto de la ventana (mínimo 700) para que el fondo llene toda la pantalla."""
        return max(int(page.height or 800), 700)

    def mostrar(contenido, pantalla, alto=760, velo=True, con_imagen=True):
        """Dibuja una pantalla: imagen de fondo (si existe) + contenido encima."""
        capas = []
        ruta_fondo = buscar_fondo(pantalla) if con_imagen else None
        if ruta_fondo:
            capas.append(
                ft.Container(
                    content=ft.Image(src=ruta_fondo, fit=ajuste_cubrir(),
                                     width=ancho_pagina(), height=alto),
                    left=0,
                    top=0,
                )
            )
            # Capa oscura semitransparente encima del fondo (para opacarlo un poquito)
            if velo:
                capas.append(ft.Container(bgcolor=VELO_FONDO, left=0, right=0, top=0, bottom=0))
        capas.append(ft.Container(content=contenido, left=0, right=0, top=0, bottom=0))
        raiz.content = ft.Stack(capas, height=alto)
        page.update()

    # ---------- Pantalla inicial (sin emojis) ----------
    def pantalla_inicio(e=None):
        estado["motivo"] = None
        estado["cred"] = None
        estado["creat"] = None
        raiz.bgcolor = FONDO

        # El título ya viene en tu imagen de fondo, así que aquí solo van el botón y el lema
        boton_empezar = crear_boton("VAMOS A EMPEZAR CON LA EXCUTRAVESURA DEL DÍA",
                                    pantalla_preguntas, color="#5e1e9e", alto=80, tamano=22)

        # Lema dentro de una cajita oscura semitransparente para que se lea sobre cualquier fondo
        lema = ft.Container(
            content=ft.Text(
                "Donde nacen las excusas más sospechosamente perfectas",
                size=22,
                weight=ft.FontWeight.W_600,
                color="#FFE9A8",
                text_align=ft.TextAlign.CENTER,
            ),
            bgcolor="#B312051F",  # morado muy oscuro con transparencia
            border_radius=30,
            padding=15,
        )

        boton_calculadora = crear_boton("CALCULADORA DE RIESGO", pantalla_calculadora,
                                        color="#3c1a6e", alto=55, tamano=18)

        contenido = ft.Column(
            [boton_empezar, boton_calculadora, lema, ft.Container(height=30)],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.END,  # todo abajo, para no tapar a la bruja ni el título
            spacing=20,
            expand=True,
        )
        mostrar(contenido, "inicio", alto=800)

    # ---------- Pantalla de preguntas ----------
    def pantalla_preguntas(e=None):
        raiz.bgcolor = FONDO

        def elegir(clave, indice):
            estado[clave] = indice
            pantalla_preguntas()

        def tarjeta(emoji, texto, clave, indice):
            """Función propia: crea una tarjeta grande seleccionable."""
            seleccionada = estado[clave] == indice
            return ft.Container(
                content=ft.Column(
                    [ft.Text(emoji, size=40),
                     ft.Text(texto, size=15, color="white", text_align=ft.TextAlign.CENTER)],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=4,
                ),
                width=165,
                height=ALTO_TARJETA,
                padding=8,
                border_radius=20,
                bgcolor=MORADO if seleccionada else MORADO_OSCURO,
                border=crear_borde(3, LILA if seleccionada else "#3c1a6e"),
                on_click=lambda ev, c=clave, i=indice: elegir(c, i),
            )

        def seccion(titulo, opciones, clave):
            # Las tarjetas se acomodan en filas de 3 (6 opciones = 3 arriba y 3 abajo)
            todas = list(enumerate(opciones))
            filas = []
            for inicio in range(0, len(todas), 3):
                filas.append(
                    ft.Row(
                        [tarjeta(em, tx, clave, i) for i, (em, tx) in todas[inicio:inicio + 3]],
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=12,
                    )
                )
            return ft.Column(
                [ft.Text(titulo, size=24, weight=ft.FontWeight.BOLD, color=LILA)] + filas,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=12,
            )

        campo = ft.TextField(
            label="¿A quién se la dirás? (opcional)",
            value=estado["destinatario"],
            width=350,
            color="white",
            border_color=LILA,
            on_change=lambda ev: estado.update({"destinatario": ev.control.value}),
        )
        texto_drama = ft.Text(f"🎭 Nivel de drama: {estado['drama']}%", size=20,
                              weight=ft.FontWeight.BOLD, color=LILA)

        def cambiar_drama(ev):
            """Se ejecuta cada vez que mueves el slider: guarda el valor y actualiza el texto."""
            estado["drama"] = int(ev.control.value)
            texto_drama.value = f"🎭 Nivel de drama: {estado['drama']}%"
            page.update()

        slider_drama = ft.Slider(
            min=0,
            max=100,
            divisions=20,
            value=estado["drama"],
            width=350,
            active_color=MORADO_CLARO,
            inactive_color="#3c1a6e",
            on_change=cambiar_drama,
        )

        listo = None not in (estado["motivo"], estado["cred"], estado["creat"])
        boton = crear_boton("😈 ¡INVOCAR EXCUSA! 😈", pantalla_carga, color=ROSA, alto=70, tamano=22)
        boton.disabled = not listo

        contenido = ft.Column(
            [
                ft.Container(height=ESPACIO_SUPERIOR_PREGUNTAS),
                seccion("🧙‍♀️ ¿Para qué necesitas la excusa?", MOTIVOS, "motivo"),
                seccion("😇 Nivel de credibilidad", CREDIBILIDAD, "cred"),
                seccion("✨ Nivel de creatividad", CREATIVIDAD, "creat"),
                campo,
                ft.Column([texto_drama, slider_drama],
                          horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=0),
                boton,
                ft.Container(height=20),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=18,
        )
        mostrar(contenido, "preguntas", alto=ALTO_PREGUNTAS)

    # ---------- Calculadora de riesgo ----------
    def panel(elementos, ancho=540):
        """Función propia: caja oscura semitransparente para que el texto se lea sobre cualquier fondo."""
        return ft.Container(
            content=ft.Column(
                elementos,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=14,
            ),
            bgcolor="#B312051F",
            border_radius=25,
            padding=25,
            width=ancho,
        )

    def pantalla_calculadora(e=None):
        raiz.bgcolor = FONDO

        campo_minutos = ft.TextField(
            label="Minutos de retraso",
            value=estado["calc_minutos"],
            width=400,
            color="white",
            border_color=LILA,
            keyboard_type=ft.KeyboardType.NUMBER,
            on_change=lambda ev: estado.update({"calc_minutos": ev.control.value}),
        )
        campo_veces = ft.TextField(
            label="Veces que ya usaste excusas con esa persona",
            value=estado["calc_veces"],
            width=400,
            color="white",
            border_color=LILA,
            keyboard_type=ft.KeyboardType.NUMBER,
            on_change=lambda ev: estado.update({"calc_veces": ev.control.value}),
        )

        texto_estrictez = ft.Text(f"Qué tan estricta es la persona: {estado['calc_estrictez']}/10",
                                  size=18, color="white")

        def cambiar_estrictez(ev):
            estado["calc_estrictez"] = int(ev.control.value)
            texto_estrictez.value = f"Qué tan estricta es la persona: {estado['calc_estrictez']}/10"
            page.update()

        slider_estrictez = ft.Slider(
            min=1,
            max=10,
            divisions=9,
            value=estado["calc_estrictez"],
            width=400,
            active_color=MORADO_CLARO,
            inactive_color="#3c1a6e",
            on_change=cambiar_estrictez,
        )

        def calcular(ev):
            """Valida los datos; si están bien, muestra el resultado, y si no, marca el error."""
            todo_bien = True

            try:
                minutos = float((campo_minutos.value or "").replace(",", "."))
                if minutos < 0 or minutos > 1440:
                    raise ValueError
                campo_minutos.error_text = None
            except ValueError:
                campo_minutos.error_text = "Escribe un número entre 0 y 1440"
                todo_bien = False

            try:
                veces = int((campo_veces.value or "").strip())
                if veces < 0 or veces > 99:
                    raise ValueError
                campo_veces.error_text = None
            except ValueError:
                campo_veces.error_text = "Escribe un número entero entre 0 y 99"
                todo_bien = False

            if todo_bien:
                pantalla_calculo_resultado(minutos, estado["calc_estrictez"], veces)
            else:
                page.update()

        contenido = ft.Column(
            [
                panel(
                    [
                        ft.Text("CALCULADORA DE RIESGO", size=30, weight=ft.FontWeight.BOLD, color=LILA,
                                text_align=ft.TextAlign.CENTER),
                        ft.Text("Descubre qué tan sospechosa sería tu excusa", size=16, color="white",
                                text_align=ft.TextAlign.CENTER),
                        campo_minutos,
                        texto_estrictez,
                        slider_estrictez,
                        campo_veces,
                        crear_boton("CALCULAR", calcular, color=ROSA, alto=60, tamano=20),
                        crear_boton("Volver al inicio", pantalla_inicio, color="#3c1a6e", alto=45, tamano=15),
                    ]
                )
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            expand=True,
        )
        mostrar(contenido, "calculadora", alto=900, con_imagen=False)

    def pantalla_calculo_resultado(minutos, estrictez, veces):
        raiz.bgcolor = FONDO
        indice = calcular_riesgo(minutos, estrictez, veces)[3]
        titulo, detalle, color = veredicto_riesgo(indice)
        comentario_gato = random.choice(COMENTARIOS_GATO_RIESGO[titulo])

        contenido = ft.Column(
            [
                panel(
                    [
                        ft.Text("ÍNDICE DE SOSPECHA", size=24, weight=ft.FontWeight.BOLD, color=LILA),
                        ft.Text(f"{indice}/100", size=70, weight=ft.FontWeight.BOLD, color=color),
                        ft.ProgressBar(value=indice / 100, color=color, bgcolor="#3c1a6e",
                                       width=420, height=20),
                        ft.Text(titulo, size=28, weight=ft.FontWeight.BOLD, color=color,
                                text_align=ft.TextAlign.CENTER),
                        ft.Text(detalle, size=16, color="white", text_align=ft.TextAlign.CENTER),
                        ft.Text("🐱", size=45),
                        ft.Text(f"\"{comentario_gato}\"", size=19, italic=True, color="#FFE9A8",
                                text_align=ft.TextAlign.CENTER),
                    ],
                    ancho=560,
                ),
                ft.Row(
                    [
                        crear_boton("Calcular otra vez", pantalla_calculadora, color=ROSA),
                        crear_boton("Inicio", pantalla_inicio, color="#3c1a6e"),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=18,
            expand=True,
        )
        mostrar(contenido, "calculadora_resultado", alto=900, con_imagen=False)

    # ---------- Pantalla de carga (sin emojis) ----------
    def pantalla_carga(e=None):
        texto_paso = ft.Text(PASOS_CARGA[0], size=26, color=LILA, text_align=ft.TextAlign.CENTER)

        contenido = ft.Column(
            [
                ft.Text("BUAJAJAJAJAJA", size=60, weight=ft.FontWeight.BOLD, color=MORADO_CLARO,
                        text_align=ft.TextAlign.CENTER),
                ft.Text("¿QUÉ EXCUSA DAREMOS HOY?", size=34, weight=ft.FontWeight.BOLD, color="white",
                        text_align=ft.TextAlign.CENTER),
                ft.ProgressRing(color=LILA, width=60, height=60),
                texto_paso,
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=25,
            expand=True,
        )
        raiz.bgcolor = FONDO_CARGA
        mostrar(contenido, "carga", alto=alto_ventana())

        def animar():
            for i in range(6):  # unos 6 segundos, el texto cambia cada segundo
                time.sleep(1)
                texto_paso.value = PASOS_CARGA[(i + 1) % len(PASOS_CARGA)]
                page.update()
            raiz.bgcolor = FONDO
            pantalla_resultado()

        threading.Thread(target=animar, daemon=True).start()

    # ---------- Pantalla de resultado ----------
    def barra(titulo, valor, textos):
        """Función propia: barra de porcentaje con color y mensaje."""
        color = "#ef476f" if valor < 40 else ("#ffd166" if valor < 70 else "#06d6a0")
        return ft.Column(
            [
                ft.Text(titulo, size=18, weight=ft.FontWeight.BOLD, color=TINTA),
                ft.ProgressBar(value=valor / 100, color=color, bgcolor="#d9c28a", height=16),
                ft.Text(f"{valor}%  {etiqueta(valor, textos)}", size=15, color=TINTA),
            ],
            spacing=4,
        )

    def pantalla_resultado(e=None):
        motivo = MOTIVOS[estado["motivo"]][1]
        cred = estado["cred"]    # 0 totalmente, 1 duden, 2 peligrosamente
        creat = estado["creat"]  # 0 normalita, 1 dramática, 2 legendaria

        drama = estado["drama"]  # 0 a 100, viene del slider

        # Elegir una excusa distinta a la anterior
        lista = EXCUSAS[motivo][creat]
        opciones = [x for x in lista if x != estado["ultima"]] or lista
        excusa = random.choice(opciones)
        estado["ultima"] = excusa

        # Drama: 0-29 nada, 30-69 una frase final, 70-100 frase de apertura + dos frases finales
        if drama >= 70:
            excusa = random.choice(DRAMA_INICIO) + " " + excusa
            excusa += " " + " ".join(random.sample(DRAMA_FRASES, 2))
        elif drama >= 30:
            excusa += " " + random.choice(DRAMA_FRASES)

        nombre = estado["destinatario"].strip()
        if nombre:
            excusa = f"{nombre}, " + minuscula_inicial(excusa)
        estado["excusas_generadas"] += 1

        # Más creativa = menos creíble, más preguntas y más risa
        base_creible = [88, 68, 45][cred]
        creible = max(5, min(99, base_creible - creat * 12 + random.randint(-8, 8)))
        preguntas = max(5, min(99, 20 + creat * 22 + cred * 8 + random.randint(-8, 8)))
        risa = max(5, min(99, 25 + creat * 30 + cred * 6 + random.randint(-8, 8)))
        # El drama también cambia el análisis: más risa y preguntas, menos credibilidad
        risa = min(99, risa + drama // 5)
        preguntas = min(99, preguntas + drama // 10)
        creible = max(5, creible - drama // 10)

        if creible >= 70:
            comentario = random.choice(COMENTARIOS_GATO["alto"])
        elif creible >= 40:
            comentario = random.choice(COMENTARIOS_GATO["medio"])
        else:
            comentario = random.choice(COMENTARIOS_GATO["bajo"])

        logros = [t for n, t in LOGROS if estado["excusas_generadas"] >= n]

        pergamino = ft.Container(
            content=ft.Column(
                [
                    ft.Text("📜 Tu excusa oficial es:", size=22, weight=ft.FontWeight.BOLD, color=TINTA),
                    ft.Text(excusa, size=22, italic=True, color=TINTA, text_align=ft.TextAlign.CENTER,
                            selectable=True),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=15,
            ),
            padding=20,
            width=700,
        )

        analisis = ft.Container(
            content=ft.Column(
                [
                    ft.Text("😂 Análisis de la excusa", size=22, weight=ft.FontWeight.BOLD, color=TINTA),
                    barra("¿Te la creerán?", creible,
                          ("❌ Ni lo sueñes", "🤔 Dudosa pero posible", "✅ Sorprendentemente creíble")),
                    barra("¿Te harán preguntas?", preguntas,
                          ("😌 Casi ninguna", "⚠️ Prepárate para explicar detalles", "🚨 Interrogatorio total")),
                    barra("¿Cuánto se reirán?", risa,
                          ("😐 Nada", "🙂 Un poquito", "😂 Muchísimo")),
                ],
                spacing=14,
            ),
            padding=20,
            width=700,
        )

        gato = ft.Container(
            content=ft.Row(
                [ft.Text("🐱", size=50), ft.Text(f"\"{comentario}\"", size=20, italic=True, color=TINTA)],
                alignment=ft.MainAxisAlignment.CENTER,
            ),
            padding=10,
            width=700,
        )

        logros_ui = ft.Column(
            [ft.Text("🏆 Logros", size=22, weight=ft.FontWeight.BOLD, color=TINTA)]
            + [ft.Text(l, size=18, color=TINTA) for l in logros]
            + [ft.Text(f"Excusas generadas: {estado['excusas_generadas']}", size=14, color=TINTA)],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=4,
        )

        async def copiar_excusa(ev):
            """Copia la excusa al portapapeles y avisa en el mismo botón."""
            try:
                if hasattr(page, "set_clipboard"):
                    page.set_clipboard(excusa)           # versiones anteriores de Flet
                else:
                    await ft.Clipboard().set(excusa)      # versiones nuevas de Flet
                boton_copiar.content.value = "¡Copiada!"
            except Exception:
                boton_copiar.content.value = "No se pudo copiar"
            page.update()

        boton_copiar = crear_boton("📋 Copiar excusa", copiar_excusa, color="#5e1e9e")

        botones = ft.Row(
            [
                boton_copiar,
                crear_boton("🔮 Otra excusa", pantalla_carga, color=ROSA),
                crear_boton("🧙‍♀️ Cambiar opciones", pantalla_preguntas, color=MORADO),
                crear_boton("🏠 Inicio", pantalla_inicio, color=MORADO_OSCURO),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            wrap=True,
        )

        contenido = ft.Column(
            [ft.Container(height=ESPACIO_SUPERIOR_RESULTADO), pergamino, analisis, gato, logros_ui,
             botones, ft.Container(height=ESPACIO_INFERIOR_RESULTADO)],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=8,
        )
        mostrar(contenido, "resultado", alto=ALTO_RESULTADO, velo=False)

    pantalla_inicio()


if __name__ == "__main__":
    if hasattr(ft, "run"):
        ft.run(main, assets_dir=ASSETS)
    else:
        ft.app(target=main, assets_dir=ASSETS)