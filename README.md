# Système d'Appel Hospitalier par Gestes

Ce projet utilise la vision par ordinateur pour permettre aux patients de communiquer des besoins essentiels via des gestes de la main. Il utilise **OpenCV** pour la capture vidéo et **MediaPipe** pour la détection précise des points de repère de la main.

## 🖐️ Gestes Reconnus

Le système reconnaît actuellement trois messages principaux :

1.  **Paume Ouverte** : "J'ai besoin d'eau."
2.  **Pouce Levé (Thumbs Up)** : "Tout va bien."
3.  **Poing Fermé** : "Urgence / Douleur !"

## 🛠️ Prérequis

Assurez-vous d'avoir Python installé, puis installez les bibliothèques nécessaires :

```bash
pip install opencv-python mediapipe
```

## 🚀 Utilisation

Lancez simplement le script Python :

```bash
python gesture.py
```

- Une fenêtre s'ouvrira affichant le flux de votre webcam.
- Placez votre main devant la caméra pour voir la détection en temps réel.
- Appuyez sur la touche **'q'** pour quitter l'application.

## 📡 Intégration IoT (Optionnel)

Le code est structuré de manière à pouvoir intégrer facilement un module ESP32 ou un autre microcontrôleur pour envoyer des alertes sans fil à une station de soins infirmier.

## 📝 Structure du Code

- `gesture.py` : Script principal contenant la logique de détection et l'interface de visualisation.
- La fonction `get_gesture` analyse les coordonnées `y` des articulations (PIP) et des bouts de doigts pour déterminer l'état de la main.
