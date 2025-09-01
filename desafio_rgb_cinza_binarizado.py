from PIL import Image
import struct

#Transforma a imagem em formato ppm
def ppm(imagem_original):
    imagem_saida = "imagem_convertida.ppm" #Caminho para imagem convertida no formato ppm
    
    #Abre a imagem original
    img = Image.open(imagem_original)
    
    #Salva a imagem convertida no formato ppm
    img.save(imagem_saida, "ppm")

#Leitura PPM (P3/P6) com suporte a 8/16 bits
def _read_header(f):
    magic = f.readline().strip()
    if magic not in (b'P3', b'P6'):
        raise ValueError("Arquivo não é PPM P3 ou P6.")
    # Juntar tokens de largura, altura e max_val ignorando comentários/linhas vazias
    tokens = []
    while len(tokens) < 3:
        line = f.readline()
        if not line:
            raise ValueError("Fim de arquivo antes do cabeçalho terminar.")
        line_strip = line.strip()
        if not line_strip or line_strip.startswith(b'#'):
            continue
        tokens.extend(line_strip.split())
    largura = int(tokens[0])
    altura  = int(tokens[1])
    max_val = int(tokens[2])
    if max_val <= 0:
        raise ValueError("max_val inválido no PPM.")
    return magic, largura, altura, max_val

def ler_ppm_normalizado(caminho_arquivo):
    """
    Lê PPM P3/P6, 8/16 bits, e devolve pixels normalizados para 0..255.
    Retorna: pixels(h x w x [R,G,B]), largura, altura
    """
    with open(caminho_arquivo, 'rb') as f:
        magic, largura, altura, max_val = _read_header(f)

        def to8(x):
            # Reescala para 0..255 mantendo proporção
            if max_val == 255:
                return x
            return int(round((x / max_val) * 255))

        pixels = []

        if magic == b'P3':
            # Ler todo restante como texto e converter para ints
            data = f.read().split()
            expected = w * h * 3
            if len(data) < expected:
                raise ValueError("PPM P3 truncado: menos amostras que o esperado.")
            it = map(int, data[:expected])
            k = 0
            for _ in range(h):
                linha = []
                for _ in range(w):
                    r = to8(next(it))
                    g = to8(next(it))
                    b = to8(next(it))
                    linha.append([r, g, b])
                    k += 3
                pixels.append(linha)

        else:  # P6 binário
            bytes_per_sample = 1 if max_val < 256 else 2
            expected_bytes = largura * altura * 3 * bytes_per_sample
            raw = f.read(expected_bytes)
            if len(raw) < expected_bytes:
                raise ValueError("PPM P6 truncado: menos bytes que o esperado.")

            k = 0
            for _ in range(altura):
                linha = []
                for _ in range(largura):
                    if bytes_per_sample == 1:
                        r = raw[k]; g = raw[k+1]; b = raw[k+2]
                        k += 3
                    else:
                        # 16-bit big-endian por especificação Netpbm
                        r = (raw[k] << 8) | raw[k+1]
                        g = (raw[k+2] << 8) | raw[k+3]
                        b = (raw[k+4] << 8) | raw[k+5]
                        k += 6
                    linha.append([to8(r), to8(g), to8(b)])
                pixels.append(linha)

    return pixels, largura, altura

#Conversões 
def rgb_para_cinza(matriz_rgb):
    altura = len(matriz_rgb)
    largura = len(matriz_rgb[0])
    cinza = []
    for i in range(altura):
        row = []
        for j in range(largura):
            r, g, b = matriz_rgb[i][j]
            # luminância perceptiva
            y = int(0.299*r + 0.587*g + 0.114*b)
            # clamp por segurança
            if y < 0: y = 0
            if y > 255: y = 255
            row.append(y)
        cinza.append(row)
    return cinza

def binarizar(matriz_cinza, threshold=128):
    altura = len(matriz_cinza)
    largura = len(matriz_cinza[0])
    out = []
    for i in range(altura):
        row = []
        for j in range(largura):
            row.append(255 if matriz_cinza[i][j] >= threshold else 0)
        out.append(row)
    return out

#Salvamento PPM P3 (max=255) 
def salvar_ppm_p3(caminho, matriz):
    altura = len(matriz)
    largura = len(matriz[0])
    with open(caminho, 'w') as f:
        f.write("P3\n")
        f.write(f"{largura} {altura}\n")
        f.write("255\n")
        for i in range(altura):
            linha_tokens = []
            for j in range(largura):
                v = matriz[i][j]
                if isinstance(v, list):  # RGB
                    r, g, b = v
                else:  # cinza/binária: replicar canais
                    r = g = b = v
                linha_tokens.append(f"{r} {g} {b}")
            f.write(" ".join(linha_tokens) + "\n")

#Salvamento BMP 24bpp 
def salvar_bmp24(caminho, matriz):
    altura = len(matriz)
    largura = len(matriz[0])

    # Tamanho da linha com padding para múltiplos de 4 bytes
    row_size = ((24 * largura + 31) // 32) * 4
    image_size = row_size * altura
    file_size = 14 + 40 + image_size  # FileHeader(14) + DIB(40)

    with open(caminho, 'wb') as f:
        # BITMAPFILEHEADER
        f.write(b'BM')                               # bfType
        f.write(struct.pack('<I', file_size))        # bfSize
        f.write(struct.pack('<H', 0))                # bfReserved1
        f.write(struct.pack('<H', 0))                # bfReserved2
        f.write(struct.pack('<I', 14 + 40))          # bfOffBits

        # BITMAPINFOHEADER (DIB)
        f.write(struct.pack('<I', 40))               # biSize
        f.write(struct.pack('<i', largura))          # biWidth
        f.write(struct.pack('<i', altura))           # biHeight (positivo = bottom-up)
        f.write(struct.pack('<H', 1))                # biPlanes
        f.write(struct.pack('<H', 24))               # biBitCount
        f.write(struct.pack('<I', 0))                # biCompression (BI_RGB)
        f.write(struct.pack('<I', image_size))       # biSizeImage
        f.write(struct.pack('<i', 2835))             # biXPelsPerMeter (~72 DPI)
        f.write(struct.pack('<i', 2835))             # biYPelsPerMeter
        f.write(struct.pack('<I', 0))                # biClrUsed
        f.write(struct.pack('<I', 0))                # biClrImportant

        padding = b'\x00' * (row_size - largura*3)

        # Dados (bottom-up, BGR)
        for i in range(altura-1, -1, -1):
            row_bytes = bytearray()
            for j in range(largura):
                v = matriz[i][j]
                if isinstance(v, list):  # RGB
                    r, g, b = v
                else:                    # cinza/binária
                    r = g = b = v
                # clamp por segurança
                r = 0 if r < 0 else (255 if r > 255 else r)
                g = 0 if g < 0 else (255 if g > 255 else g)
                b = 0 if b < 0 else (255 if b > 255 else b)
                row_bytes.extend((b, g, r))  # BGR
            f.write(row_bytes)
            f.write(padding)

#Execução 
if __name__ == "__main__":
    imagem_original = ppm('imagem_original.jpg') #Coloque aqui o endereço da sua imagem
    imagem_ppm = "imagem_convertida.ppm"   
    threshold = 128                  # Esse valor pode ser ajustado

    pixels, largura, altura = ler_ppm_normalizado(imagem_ppm)
    img_cinza   = rgb_para_cinza(pixels)
    img_bin     = binarizar(img_cinza, threshold)

    # PPMs (P3) para inspeção
    salvar_ppm_p3("imagem_cinza.ppm",   img_cinza)
    salvar_ppm_p3("imagem_binaria.ppm", img_bin)

    # BMPs (24bpp) visualizáveis
    salvar_bmp24("imagem_cinza.bmp",    img_cinza)
    salvar_bmp24("imagem_binaria.bmp",  img_bin)

    print("OK! Gerados: imagem_cinza.ppm/.bmp e imagem_binaria.ppm/.bmp")
