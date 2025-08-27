import cv2

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640) # Adicionado
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480) # Adicionado

if not cap.isOpened():
    print("Erro: Não foi possível abrir a câmera com DShow.")
else:
    print("Câmera aberta com sucesso usando DShow!")
    while True:
        ret, frame = cap.read()
        print(f"Retorno de cap.read(): {ret}") # Adicionado
        if not ret:
            print("Erro: Não foi possível ler o frame da câmera.")
            break
        cv2.imshow("Teste de Webcam com DShow", frame)
        if cv2.waitKey(30) & 0xFF == ord("q"):
            break

cap.release()