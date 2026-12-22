import pyttsx3 as voz				#Importacion de la libreria encargada de la voz artificial
import speech_recognition as sr			#Importacion de la libreria de reconocimiento de voz
import RPi.GPIO as GPIO				#Importacion de la libreria para manejo de pines de la RBPi4

def accion(comeaudio):					#declaracion de una funcion
	comeaudio = comeaudio.split(' ')		#Separa el texto guardado en una lista ['enciende', 'el', ...]

	apagar = ('abajo' or 'apagar' or 'apaga') in comeaudio			#|
	encender = ('enciende' or 'encender' or 'arriba') in comeaudio	#| Busca en la lista separada una palabra
	cocina = ('cocina') in comeaudio								#| clave para guardarla en una variable
	sala = ('sala') in comeaudio									#|
	celular = ('celular' or 'cargador') in comeaudio				#|

	if encender is True:					#Si encuentra la palabra almacenada en encender entrara a esta condicional
		if cocina is True:					#Si en la lista encuentra la palabra ventilador entra a esta condicional
			GPIO.output(pin1, GPIO.HIGH)	#Cambia el estado a alto para encender el aparato
		elif sala is True:
			GPIO.output(pin2, GPIO.HIGH)
		elif celular is True:
			GPIO.output(pin3, GPIO.HIGH)
	elif apagar is True:					#Si encuentra la palabra almacenada en apagar entrara a esta condicional
		if cocina is True:
			GPIO.output(pin1, GPIO.LOW)		#Cambia el estado a bajo para apagar el aparato
		elif sala is True:
			GPIO.output(pin2, GPIO.LOW)
		elif celular is True:
			GPIO.output(pin3, GPIO.LOW)

GPIO.setmode(GPIO.BOARD)	#Damos instruccion de usar la numeracion externa de la RBPi

pin1 = 11	#|
pin2 = 12	#| Declaracion de las variables de los pines de la raspberry
pin3 = 13	#|

GPIO.setup(pin1, GPIO.OUT)		#|
GPIO.output(pin1, GPIO.LOW)		#|
GPIO.setup(pin2, GPIO.OUT)		#| Declaracion de los pines como salidas
GPIO.output(pin2, GPIO.LOW)		#| Declaracion de los pines como estado bajo
GPIO.setup(pin3, GPIO.OUT)		#|
GPIO.output(pin3, GPIO.LOW)		#|

vai = voz.init()				#Inicio de la variable que se encargara de la voz artificial
vai.setProperty('rate', 140)			#Se declara la velocidad con la que hablara ppm = 140
vai.setProperty('voice', 'spanish-latin-am')	#Declaramos la voz y el idioma
vai.say('Que necesitas?')			#Reproduce lo que esta entre comillas con la voz artificial
vai.runAndWait()				#Va a correr y esperar la instruccion

rm = sr.Recognizer() 	#Creacion del objeto para guardar el reconocimiento de voz con el metodo Recognizer
op = 1			#Variable que domina el ciclo While

while op == 1:
	with sr.Microphone() as source:			#Declaramos como fuente el microfono USB
		print("Dame una instruccion")		#Imprime el mensaje para saber que podemos ordenar
		audio = rm.listen(source)		#Va a guardar lo que escuche con el metodo listen y lo guardara en la fuente

	try: 									#Si sale bien el reconocimiento se va a intentar hacer lo siguiente
		comando = rm.recognize_google(audio, language= 'es-MX')		#Usando una api de Google para entender el audio y lo guardara
		print("Creo que dijiste: " + comando)				#Va a imprimir el mensaje mas lo que se guardo en la variable comando
		accion(comando)							#Manda llamar la funcion para implementar las acciones

	except sr.UnknownValueError:		#en caso de que la api de Google no entienda
		print("No te pude entender")	#imprime un mensaje que le notifique al usuario

	except sr.RequestError as e:						#Para acciones mas especificas que ocupen conexion a internet si no existe conexion
		print("No se obtuvo alguna respuesta de Google; {0}".format(e))	#Le notifica al usario que no hubo respuesta de Google
