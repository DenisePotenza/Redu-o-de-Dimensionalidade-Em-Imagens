# 🖼️ Conversão de Imagem para Tons de Cinza e Binarização (Sem Bibliotecas Externas)

![Python Badge](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Status](https://img.shields.io/badge/Status-Finalizado-brightgreen)

## 📌 Sobre o Projeto

Este projeto demonstra como é possível processar imagens **do zero**, sem usar bibliotecas externas como OpenCV ou Pillow.
O código lê uma imagem no formato **PPM**, converte para **tons de cinza**, aplica **binarização** e salva o resultado em **BMP**, tudo manipulando os bytes manualmente.

✅ Ideal para quem quer aprender **processamento de imagens em baixo nível**.

---

## ✨ Funcionalidades

✔️ Leitura de imagens no formato JPG
✔️ Conversão de imagens no formato **PPM (P6)**
✔️ Conversão para **escala de cinza**
✔️ Conversão para **imagem binária** (com limiar ajustável)
✔️ Salvamento no formato **BMP**
✔️ Usadas bibliotecas:
    * **PIL** - somente para leitura de imagem JPG;
    * **Struct** - usada na conversão da imagem **PPM** para **BMP**

---

## 📂 Estrutura do Projeto

```
📦 conversor-imagens
 ┣ 📜 main.py        # Código principal
 ┣ 🖼️ imagem_original.jpg #Imagem de entrada JPG
 ┣ 🖼️ imagem_convertida.ppm # Imagem de entrada (PPM)
 ┣ 🖼️ imagem_cinza.ppm  #Saída em tons de cinza (PPM)
 ┣ 🖼️ imagem_cinza.bmp  #Saída em tons de cinza
 ┣ 🖼️ imagem_binaria.ppm    #Saída binária (PPM)
 ┣ 🖼️ imagem_binaria.bmp # Saída binária
 ┗ 📜 README.md      # Documentação
```

---

## 🛠️ Tecnologias

* **Python 3**
* Manipulação manual de bytes

---

## 🚀 Como Executar

1. Clone o repositório:

   ```bash
   git clone https://github.com/seuusuario/conversor-imagens.git
   cd conversor-imagens
   ```
2. Coloque uma imagem **.jpg** na pasta do projeto.
3. Execute o script:

   ```bash
   python main.py
   ```
4. O programa irá gerar:

   * `imagem_cinza.ppm`
   * `imagem_cinza.bmp`
   * `imagem_binaria.ppm`
   * `imagem_binaria.bmp`

---

## 🖼️ Exemplo de Resultado

| Original (PPM)                            | Tons de Cinza                                          | Binarizada                                               |
| ----------------------------------------- | ------------------------------------------------------ | -------------------------------------------------------- |
| ![input](imagem_original.jpg) | ![gray](imagem_cinza.bmp) | ![binary](imagem_binaria.bmp) |

---

## 🔍 Observações

* O formato **PPM** é simples e ideal para manipulação manual.
* O projeto foi desenvolvido para fins **educacionais**, mostrando como criar algoritmos básicos de processamento de imagens.

---

## 📜 Licença

Sinta-se livre para usar e modificar.

---