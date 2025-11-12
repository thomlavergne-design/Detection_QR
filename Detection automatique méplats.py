import cv2
import numpy as np

# Capture de l'image à partir de la caméra
cap = cv2.VideoCapture(1)
ret, frame = cap.read()
cap.release()

if not ret:
    print("Échec de la capture de l'image")
else:
    # Prétraitement de l'image
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    edged = cv2.Canny(gray, 50, 150)

    # Détection des cercles pour trouver le cylindre
    circles = cv2.HoughCircles(edged, cv2.HOUGH_GRADIENT, 1, 20, param1=50, param2=30, minRadius=1, maxRadius=0)
    if circles is not None:
        circles = np.uint16(np.around(circles))
        for i in circles[0, :]:
            center = (i[0], i[1])
            radius = i[2]
            # Dessiner le cercle détecté
            cv2.circle(frame, center, radius, (0, 255, 0), 2)

            # Détection des lignes pour trouver le méplat
            lines = cv2.HoughLinesP(edged, 1, np.pi/180, threshold=100, minLineLength=50, maxLineGap=10)
            if lines is not None:
                for line in lines:
                    x1, y1, x2, y2 = line[0]
                    cv2.line(frame, (x1, y1), (x2, y2), (0, 0, 255), 2)

                    # Calculer l'angle de la ligne par rapport à l'horizontale
                    angle = np.degrees(np.arctan2(y2 - y1, x2 - x1))
                    print(f"Angle de la ligne par rapport à l'horizontale: {angle} degrés")

                    # Calculer l'angle entre les bords du méplat et le centre du cylindre
                    # Supposons que la ligne est un bord du méplat
                    # Calculer les vecteurs depuis le centre du cercle vers les points de la ligne
                    vector1 = (x1 - center[0], y1 - center[1])
                    vector2 = (x2 - center[0], y2 - center[1])

                    # Calculer l'angle entre ces vecteurs
                    angle_between = np.degrees(np.arctan2(vector2[1], vector2[0]) - np.arctan2(vector1[1], vector1[0]))
                    print(f"Angle entre les bords du méplat et le centre du cylindre: {angle_between} degrés")

    # Affichage de l'image
    cv2.imshow('Image', frame)
    cv2.waitKey(0)
    cv2.destroyAllWindows()