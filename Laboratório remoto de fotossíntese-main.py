from microbit import *
import CCS811

# --- SENSOR ---
sensor = CCS811.CCS811(addr=90)
sleep(1000)

# --- CONTROLO ---
logging = False

intervalo = 2            # intervalo de tempo em segundos entre medições 
contador = 0             # conta segundos até próxima medição
tempo_total = 0          # tempo total decorrido desde início do logging

filename = "dados.csv"

# Cabeçalho da tabela
buffer = "tempo,temperatura,luminosidade,CO2\n"

# --- FUNÇÃO PARA GUARDAR FICHEIRO ---
def guardar():
    f = open(filename, "w")
    f.write(buffer)
    f.close()

while True:

    # ---------------- BOTÕES ----------------
    if button_a.was_pressed():
        logging = True
        display.show(Image.YES)
        sleep(500)
        display.clear()

    if button_b.was_pressed():
        logging = False
        display.show(Image.NO)
        sleep(500)
        display.clear()

    if button_a.is_pressed() and button_b.is_pressed():
        logging = False
        contador = 0
        tempo_total = 0

        buffer = "tempo,temperatura,luminosidade,CO2\n"
        guardar()

        display.show(Image.SKULL)
        sleep(1000)
        display.clear()

    # ---------------- RELÓGIO BASE ----------------
    sleep(1000)          
    if logging:
        contador += 1
        tempo_total += 1

    # ---------------- AQUISIÇÃO ----------------
    if logging and contador >= intervalo:

        contador = 0  # reinicia intervalo

        if sensor.data_ready():

            temperature = round(pin0.read_analog() * 330 / 1023)
            light = display.read_light_level()
            co2 = sensor.eCO2

            buffer += "{},{},{},{}\n".format(
                tempo_total,
                temperature,
                light,
                co2
            )

            guardar()

            display.show(Image.HEART)
            sleep(500)
            display.clear()