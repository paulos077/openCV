import cv2
import mediapipe as mp

mp_hands = mp.solutions.hands
hands = mp_hands.Hands()
mp_draw = mp.solutions.drawing_utils

# Usar cv2.CAP_DSHOW para forçar o backend DirectShow no Windows
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

# Definir resolução da câmera (opcional, mas recomendado para consistência)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

# Criar a janela do OpenCV explicitamente
cv2.namedWindow("Hand Gesture Recognition", cv2.WINDOW_NORMAL)

def count_fingers(hand_landmarks):
    fingers = []
    # Polegar
    # A lógica para o polegar pode variar um pouco dependendo da orientação da mão.
    # Esta é uma abordagem comum para detectar se o polegar está estendido.
    if hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_TIP].x < hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_IP].x:
        fingers.append(1)
    else:
        fingers.append(0)

    # Outros dedos (indicador, médio, anelar, mínimo)
    # Verifica se a ponta do dedo está acima da articulação PIP (proximal interphalangeal)
    for id in range(1, 5):
        if hand_landmarks.landmark[mp_hands.HandLandmark(id*4)].y < hand_landmarks.landmark[mp_hands.HandLandmark(id*4 - 2)].y:
            fingers.append(1)
        else:
            fingers.append(0)
    return fingers

while True:
    success, img = cap.read()
    if not success:
        print("Erro: Não foi possível ler o frame da câmera. Verifique se a câmera está conectada e funcionando.")
        break

    # Inverter a imagem horizontalmente para uma visualização mais intuitiva (como um espelho)
    img = cv2.flip(img, 1)

    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(img_rgb)

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            # Desenhar os pontos de referência da mão e as conexões
            mp_draw.draw_landmarks(img, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            fingers = count_fingers(hand_landmarks)
            total_fingers = fingers.count(1)

            gesture = ""
            if total_fingers == 5:
                gesture = "Mao Aberta"
            elif total_fingers == 0:
                gesture = "Mao Fechada"
            else:
                gesture = "Movimento Invalido"

            # Exibir o texto do gesto na tela
            cv2.putText(img, gesture, (10, 70), cv2.FONT_HERSHEY_PLAIN, 3, (0, 255, 0), 3)

    cv2.imshow("Hand Gesture Recognition", img)

    # Aumentar o tempo de espera para 30ms para melhor exibição
    if cv2.waitKey(30) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()