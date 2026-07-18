import random
import sounddevice as sd
from scipy.io.wavfile import write
import speech_recognition as sr
from deep_translator import GoogleTranslator

# ===========================
# PALABRAS
# ===========================

words_by_level = {
    "facil": [
        "gato",
        "perro",
        "manzana",
        "leche",
        "sol"
    ],
    "medio": [
        "banano",
        "escuela",
        "amigo",
        "ventana",
        "amarillo"
    ],
    "dificil": [
        "tecnologia",
        "universidad",
        "informacion",
        "pronunciacion",
        "imaginacion"
    ]
}

# ===========================
# GRABAR AUDIO
# ===========================

def grabar():
    fs = 44100
    segundos = 5

    print("\n🎤 Habla ahora...")

    audio = sd.rec(
        int(segundos * fs),
        samplerate=fs,
        channels=1,
        dtype="int16"
    )

    sd.wait()

    write("voz.wav", fs, audio)

    print("✅ Grabación terminada.")

# ===========================
# RECONOCER VOZ
# ===========================

def reconocer():
    recognizer = sr.Recognizer()

    with sr.AudioFile("voz.wav") as source:
        audio = recognizer.record(source)

    try:
        texto = recognizer.recognize_google(audio, language="en-US")
        return texto.lower()

    except sr.UnknownValueError:
        return ""

    except sr.RequestError:
        print("❌ Error al conectar con Google.")
        return ""

# ===========================
# TRADUCIR
# ===========================

def traducir(palabra):
    return GoogleTranslator(
        source="es",
        target="en"
    ).translate(palabra).lower()

# ===========================
# INTERFAZ
# ===========================

print("=" * 40)
print("🎮 HABLA CORRECTO 🎮")
print("=" * 40)
print("📚 Pronuncia la traducción al inglés.")
print("⭐ Ganas 1 punto por cada acierto.")
print("❌ Pierdes después de 3 errores.")
print("=" * 40)

nivel = input("Elige dificultad (facil / medio / dificil): ").lower()

while nivel not in words_by_level:
    nivel = input("⚠️ Nivel inválido. Intenta otra vez: ").lower()

# ===========================
# VARIABLES
# ===========================

puntos = 0
errores = 0
ultima_palabra = ""

# ===========================
# JUEGO
# ===========================

while errores < 3:

    while True:
        palabra = random.choice(words_by_level[nivel])

        if palabra != ultima_palabra:
            ultima_palabra = palabra
            break

    traduccion = traducir(palabra)

    print("\n--------------------------------")
    print(f"📖 Palabra: {palabra}")
    print("--------------------------------")

    input("Presiona ENTER para comenzar...")

    grabar()

    respuesta = reconocer()

    print("🗣 Dijiste:", respuesta)
    print("✅ Traducción correcta:", traduccion)

    if respuesta == traduccion:
        print("🎉 ¡Correcto!")
        puntos += 1

    else:
        print("❌ Incorrecto.")
        errores += 1

    print(f"\n⭐ Puntos: {puntos}")
    print(f"❌ Errores: {errores}/3")

# ===========================
# FIN
# ===========================

print("\n" + "=" * 40)
print("💀 GAME OVER 💀")
print("=" * 40)
print(f"🏆 Puntaje final: {puntos}")

if puntos >= 5:
    print("🥇 ¡Excelente pronunciación!")

elif puntos >= 3:
    print("🥈 ¡Muy buen trabajo!")

else:
    print("📚 Sigue practicando inglés. ¡Puedes mejorar!")