# - Recepção e Protocolo:
#     - Aguardar conexões/mensagens de clientes.
#     - Interpretar as requisições recebidas. É necessário definir e implementar um protocolo de aplicação simples sobre UDP para que o cliente requisite arquivos (Exemplo de formato de requisição: GET /nome_do_arquivo.ext).
# -Processamento da Requisição:
#     - Verificar se o arquivo solicitado existe.
#     - Se o arquivo não existir: Enviar uma mensagem de erro claramente definida pelo seu protocolo para o cliente.
# - Transmissão do Arquivo (se existir):
#     - O arquivo a ser transmitido deve ser relativamente grande (ex: > 1 MB) para justificar a segmentação.
#     - Segmentação: Dividir o arquivo em múltiplos segmentos/pedaços para envio em datagramas UDP.
#     - Cabeçalho Customizado: Cada segmento enviado deve conter informações de controle definidas pelo seu protocolo (ver “Considerações de Protocolo” abaixo).
#     - Retransmissão: Implementar lógica para reenviar segmentos específicos caso o cliente solicite (devido a perdas ou erros).


#Verificar se o arquivo solicitado existe.
import zlib
import os

def checkFile():
    filename = "test.txt"
    try:
        with open(filename, "r", encoding="utf-8") as file:
            lines = file.readlines()
            print('Conteúdo do arquivo:')  
            for li in lines:
                print(li.strip())
    except FileNotFoundError:
        print(f"Arquivo {file} não encontrado")
    except Exception as e:
        return f"ERRO: {str(e)}"
def calcular_checksum(data: bytes) -> int:
    """
    Calcula o checksum CRC32 de um bloco de dados.
    """
    return zlib.crc32(data) & 0xffffffff  # garante valor positivo

def montar_arquivo(segmentos: dict, destino: str):
    """
    Monta um arquivo a partir de segmentos recebidos.
    - segmentos: dicionário {seq_num: dados_bytes}
    - destino: caminho do arquivo final
    """
    with open(destino, "wb") as f:
        for seq in sorted(segmentos.keys()):
            f.write(segmentos[seq])
    print(f"Arquivo montado com sucesso: {destino}")

def log_debug(msg: str):
    """
    Exibe mensagens de debug formatadas.
    """
    print(f"[DEBUG] {msg}")

def dividir_arquivo(caminho: str, tamanho_bloco: int):
    """
    Lê um arquivo e retorna uma lista de segmentos de bytes.
    """
    segmento = []

    with open(caminho, "rb") as f:
        while True:
            bloco = f.read(tamanho_bloco)
            if not bloco 
                break
            segmentos.append(bloco)
    return segmentos

def arquivo_existe(caminho: str) -> bool:
    """
    Retorna True se o arquivo existir, False caso contrário.
    """
    return os.path.isfile(caminho)

def simular_perda(probabilidade: float) -> bool:
    """
    Retorna True se o pacote deve ser descartado, False caso contrário.
    probabilidade: valor entre 0 e 1 (ex: 0.1 = 10% de chance)
    """
    return random.random() < probabilidade

def mostrar_progresso(atual: int, total: int):
    porcentagem = (atual / total) * 100
    print(f"[PROGRESSO] {porcentagem:.2f}% concluído")