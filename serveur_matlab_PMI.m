close all ; clear all;

port = 5000;

% Création du serveur TCP qui écoute sur toutes les interfaces (0.0.0.0)
server = tcpserver("0.0.0.0", port);
disp("Waiting for mBot2 connection...")

% Initialisation du stockage des données
distance_data = []; % Tableau pour stocker les distances reçues
time_data = [];     % Tableau pour stocker les timestamps

% Démarrage du chronomètre
tic

% Boucle principale de réception
while true
    % Vérifier si des données sont disponibles
    if server.NumBytesAvailable > 0
        % Lecture de la ligne de données entrante
        data = readline(server);

        % Conversion de la chaîne en valeur numérique
        distance = str2double(data);

        % Stockage de la distance et du temps écoulé
        distance_data(end+1) = distance;
        time_data(end+1) = toc;

        % Affichage de la distance dans la console
        fprintf("Distance: %.2f cm\n", distance);
    end
end
