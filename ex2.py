import cv2

#Carrega a imagem do disco
#Certifique-se de que o caminho da imagem está correto
img = cv2.imread("image.jpg")

#Verifica se a imagem foi carregada corretamente
if img is None:
    print("Erro:Não foi possível carregar a imagem. Verifique o caminho do ficheiro.")
else:
    #Converte a imagem colorida (BGR) para escaçla de cinza
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    #Exibe a imagem em escala de cinza numa janela chamada 'Cinza'
    cv2.imshow("Cinza",gray)#o gray serve pra deixar a imagem cinza

    #Espera indefinidamente por uma tecla pressionada
    #O valor 0 significa que espera para sempre
    cv2.waitKey(0)

    #Destrói todas as janelas criadas pelo CV2
    cv2.destroyAllWindows()
