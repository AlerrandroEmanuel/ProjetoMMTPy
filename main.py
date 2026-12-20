
import pygame
from pynput import keyboard
from pathlib import Path
import threading
import sys


# ==========================================
# CONFIGURAÇÕES
# ==========================================

PASTA = Path(__file__).parent / "imagens"

LARGURA = 600
ALTURA = 600

FPS = 60


# ==========================================
# GRUPOS DE TECLAS
# ==========================================

GRUPO_M1 = {
    'z', 'a', 'q', '1', "'",
    'ctrl', 'shift', 'tab', 'esc'
}

GRUPO_M2 = {
    'x', 'e', 'd', 'space', 'r', 'f', 't', 'v',
    'i', 'o', 'p', 'g', 'h', 'j', 'k', 'l',
    'b', 'n', 'm', 'enter'
}

GRUPO_M3 = {
    '2', 'w', 's', 'c', 'alt', '3', '4', '5'
}


# ==========================================
# CONTROLE DO TECLADO
# ==========================================

teclas_pressionadas = set()
bloqueio = threading.Lock()


def identificar_tecla(tecla):

    try:
        return tecla.char.lower()

    except AttributeError:

        especiais = {
            keyboard.Key.ctrl: 'ctrl',
            keyboard.Key.ctrl_l: 'ctrl',
            keyboard.Key.ctrl_r: 'ctrl',

            keyboard.Key.shift: 'shift',
            keyboard.Key.shift_l: 'shift',
            keyboard.Key.shift_r: 'shift',

            keyboard.Key.tab: 'tab',
            keyboard.Key.esc: 'esc',
            keyboard.Key.space: 'space',
            keyboard.Key.enter: 'enter',

            keyboard.Key.alt: 'alt',
            keyboard.Key.alt_l: 'alt',
            keyboard.Key.alt_r: 'alt',
        }

        return especiais.get(tecla)


def ao_pressionar(tecla):

    nome = identificar_tecla(tecla)

    if nome:

        with bloqueio:
            teclas_pressionadas.add(nome)


def ao_soltar(tecla):

    nome = identificar_tecla(tecla)

    if nome:

        with bloqueio:
            teclas_pressionadas.discard(nome)


# ==========================================
# MONITORAMENTO DO TECLADO
# ==========================================

monitor_teclado = keyboard.Listener(
    on_press=ao_pressionar,
    on_release=ao_soltar
)

monitor_teclado.start()


# ==========================================
# INICIALIZAÇÃO DO PYGAME
# ==========================================

pygame.init()

tela = pygame.display.set_mode((LARGURA, ALTURA))

pygame.display.set_caption("ProjetoMMTPy")

relogio = pygame.time.Clock()


# ==========================================
# CARREGAMENTO DAS IMAGENS
# ==========================================

nomes_imagens = [
    "M0",
    "M1",
    "M2",
    "M3",
    "diabackground",
    "noitebackground"
]

imagens = {}

for nome in nomes_imagens:

    caminho = PASTA / f"{nome}.png"

    if not caminho.exists():

        print(f"Imagem não encontrada: {caminho}")

        monitor_teclado.stop()
        pygame.quit()

        sys.exit()

    imagem_original = pygame.image.load(
        caminho
    ).convert_alpha()

    imagens[nome] = pygame.transform.smoothscale(
        imagem_original,
        (LARGURA, ALTURA)
    )


# ==========================================
# BACKGROUND PELO HORÁRIO
# ==========================================

def obter_background():

    hora = pygame.time.get_ticks()

    # Horário local do computador.
    horario = __import__('datetime').datetime.now()

    if 5 <= horario.hour < 19:
        return "diabackground"

    return "noitebackground"


# ==========================================
# IDENTIFICAR FRAME
# ==========================================

def obter_frame():

    with bloqueio:
        teclas = set(teclas_pressionadas)

    m1 = bool(teclas & GRUPO_M1)
    m2 = bool(teclas & GRUPO_M2)
    m3 = bool(teclas & GRUPO_M3)

    # Prioridade: M2 > M1 > M3 > M0

    if m2:
        return "M2"

    if m1:
        return "M1"

    if m3:
        return "M3"

    return "M0"


# ==========================================
# ATUALIZAR TELA
# ==========================================

def atualizar_tela(frame, background):

    tela.blit(imagens[background], (0, 0))

    tela.blit(imagens[frame], (0, 0))

    pygame.display.flip()


# ==========================================
# LOOP PRINCIPAL
# ==========================================

frame_atual = None
background_atual = None

executando = True

try:

    while executando:

        for evento in pygame.event.get():

            if evento.type == pygame.QUIT:
                executando = False

        novo_frame = obter_frame()
        novo_background = obter_background()

        if (
            novo_frame != frame_atual or
            novo_background != background_atual
        ):

            atualizar_tela(
                novo_frame,
                novo_background
            )

            frame_atual = novo_frame
            background_atual = novo_background

        relogio.tick(FPS)


finally:

    monitor_teclado.stop()

    pygame.quit()
