import cyberpi
import time
import socket

# Wi-Fi credentials
WIFI_SSID = " "  # Nom du réseau 
WIFI_PASSWORD = " " # Mot de passe 

# Configuration serveur MATLAB
SERVER_IP = "IP"  # Adresse IP de  votre ordinateur
SERVER_PORT = 5000

# Connexion WiFi 
cyberpi.display.show_label("Connecting WiFi", 16)
cyberpi.wifi.connect(WIFI_SSID, WIFI_PASSWORD)

# Attente de la connexion
while not cyberpi.wifi.is_connected():
    time.sleep(0.5)


cyberpi.display.show_label("WiFi Connected", 16)
time.sleep(1)

# Création et connexion du socket TCP
sock = socket.socket()
sock.connect((SERVER_IP, SERVER_PORT))

cyberpi.display.show_label("Connected to PC", 16)
time.sleep(1)


# Boucle principale : envoi des données de distance
while True:
    # Lecture de la distance du capteur ultrasonique
    distance = cyberpi.ultrasonic2.get()

    # Formatage et envoi de la distance au serveur
    msg = str(distance) + "\n"
    sock.send(msg.encode())

    time.sleep(0.1)  # Fréquence d'envoi : 10 Hz