import pyttsx3
import speech_recognition as sr
import pywhatkit
import yfinance as yf
import pyjokes
import webbrowser
import datetime
import wikipedia
import pyaudio

# Opciones de voz / Idioma
id1 = "HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_EN-US_ZIRA_11.0"

# Escuchar nuestro microfono - Devuelve Audio como texto
def transformar_audio_en_texto():
     # Almacenar recognizer en variable
     r = sr.Recognizer()

     # Configurar el Microfono
     with sr.Microphone() as origen:
          
          # Tiempo de espera
          r.pause_threshold = 0.8

          # informar que comenzo la grabacion
          print("Ya puedes hablar")

          # Guardar lo escuchado como audio
          audio = r.listen(origen)

          try:
               # Buscar en Google
               pedido = r.recognize_google(audio, lenguage="es-VE")

               # Prueba de que ingreso
               print("Dijiste: " + pedido)

               # Devolver pedido
               return pedido
          
          # En caso de no comprenderel Audio
          except sr.UnknownValueError:
               
               # Prueba de que no comprendio el Audio
               print("No entení!!!")

               # Devolver error
               return "Sigo esperando"
          
          # En caso de no resolver el pedido
          except sr.RequestError:
                
                # Prueba de que no comprendio el Audio
                print("No hay servicio!!!")

                # Devolver error
                return "Sigo esperando"
          
          # Error inesperado
          except:
               
               # Prueba de que no comprendio el Audio
                print("Algo no ha salido bien!!!")

                # Devolver error
                return "Sigo esperando"
          
# Funcion para que el asistente pueda ser escuchado
def hablar(mensaje):

     # Encender el motor de pyttsx3
     engine = pyttsx3.init()
     engine.setProperty("voice",id1)

     # Pronunciar mensaje
     engine.say(mensaje)
     engine.runAndWait()

# informar el dia de la semana
def pedir_dia():

     # Crear variable con datos de hoy
     dia = datetime.date.today()
     print(dia)

     # Crear una variable para el dia de la semana
     dia_semana = dia.weekday()
     print(dia_semana)

     # Diccionario con nombres de dias
     calendario = {0: "Lunes",
                   1: "Martes",
                   2: "Miércoles",
                   3: "Jueves",
                   4: "Viernes",
                   5: "Sábado",
                   6: "Domingo"
                   }
     
     # Decir dia de la semana
     hablar(f"Hoy es {calendario[dia_semana]}")

# Informar que hora es
def pedir_hora():

     # Crear variable con datos de la hora
     hora = datetime.datetime.now()
     hora_actual = hora.strftime("%I:%M %p")
     print(hora_actual)

     # Decir la hora
     hablar(f"Son las {hora_actual}")

# Funcion saludo inicial
def saludo_inicial():

     # Crear variable con datos de hora
     hora = datetime.datetime.now()
     if hora.hour < 6 or hora.hour >= 20:
          momento = "Buenas noches"
     elif 6 <= hora.hour < 13:
          momento = "Buenos días"
     else:
          momento = "Buenas tardes"

     # Decir el saludo
     hablar(f"{momento} Hola soy Ylich, tu asistente personal. ¿En qué puedo ayudarte?")

# Funcion principal del asistente
def pedir_cosas():

     # Activar saludo inicial
     saludo_inicial()

     # Variable de corte
     comenzar = True

     # Loop inicial
     while comenzar:

          # Activar el microfono y guardar el pedido en un string
          pedido = transformar_audio_en_texto().lower()

          if "abrir youtube" in pedido:
               hablar("Abriendo YouTube")
               webbrowser.open("https://www.youtube.com")
               continue
          elif "abrir navegador" in pedido:
               hablar("Abriendo navegador")
               webbrowser.open("https://www.google.com")
               continue
          elif "qué día es hoy" in pedido:
               pedir_dia()
               continue
          elif "qué hora es" in pedido:
               pedir_hora()
               continue
          elif "buscar en wikipedia" in pedido:
               hablar("Buscando en Wikipedia")
               pedido = pedido.replace("buscar en wikipedia", "")
               wikipedia.set_lang("es")
               resultado = wikipedia.summary(pedido, sentences=1)
               hablar("Según Wikipedia " + resultado)
               continue
          elif "buscar en internet" in pedido:
               hablar("Buscando en internet")
               pedido = pedido.replace("buscar en internet", "")
               pywhatkit.search(pedido)
               hablar("Esto es lo que he encontrado")
               continue
          elif "reproducir" in pedido:
               hablar("Reproduciendo en YouTube")
               pedido = pedido.replace("reproducir", "")
               pywhatkit.playonyt(pedido)
               continue
          elif "chiste" in pedido:
               hablar("Claro, aquí tienes uno")
               hablar(pyjokes.get_joke("es"))
               continue
          elif "precio de las acciones de" in pedido:
               accion = pedido.split("de")[-1].strip()
               cartera = {"apple": "AAPL", "google": "GOOGL", "microsoft": "MSFT", "amazon": "AMZN", "facebook": "META"}
               try:
                    accion_buscada = cartera[accion]
                    accion_buscada = yf.Ticker(accion_buscada)
                    precio_actual = accion_buscada.info["regularMarketPrice"]
                    hablar(f"El precio de las acciones de {accion} es {precio_actual} dólares")
                    continue
               except:
                    hablar("Lo siento, no tengo información sobre esa acción.")
                    continue
          elif "adiós" in pedido:
               hablar("Hasta luego, que tengas un buen día")
               break

