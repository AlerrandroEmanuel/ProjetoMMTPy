# ProjetoMMTPy

Aplicativo desktop desenvolvido em Python com Pygame para exibir imagens de acompanhamento do teclado, com representação visual permanente do mouse.

## Funcionalidades

- Monitoramento global do teclado, inclusive em segundo plano.
- Reconhecimento de três grupos de teclas.
- Exibição de quatro imagens: M0, M1, M2 e M3.
- Prioridade automática entre os grupos.
- Background diurno e noturno automático.
- Janela de 600x600 pixels.
- Imagens originais em PNG com resolução de 1000x1000.

## Grupos de teclas

**M1**
- Z, A, Q e 1.
- Ctrl, Shift, Tab e Esc.
- Apóstrofo (').

**M2**
- X, E, D, Space, R, F, T e V.
- I, O, P, G, H, J, K e L.
- B, N, M e Enter.

**M3**
- 2, W, S e C.
- Alt, 3, 4 e 5.

**M0**
- Nenhuma tecla dos grupos anteriores pressionada.

Observação: a tecla Fn pode não ser detectável, dependendo do teclado e do hardware.

## Prioridade das imagens

1. M2 — maior prioridade.
2. M1.
3. M3.
4. M0 — estado normal.

## Backgrounds

- `diabackground.png`: das 05:00 às 18:59.
- `noitebackground.png`: das 19:00 às 04:59.

O programa utiliza o horário local do computador.

## Estrutura do projeto

```text
ProjetoMMTPy/
├── imagens/
│   ├── M0.png
│   ├── M1.png
│   ├── M2.png
│   ├── M3.png
│   ├── diabackground.png
│   └── noitebackground.png
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Requisitos

- Python 3.13
- Pygame 2.6.1
- Pynput 1.8.2

## Instalação

Instale as dependências:

```powershell
py -3.13 -m pip install -r requirements.txt
```

Execute o programa:

```powershell
py -3.13 main.py
```

## Gerar executável

Instale o PyInstaller:

```powershell
py -3.13 -m pip install pyinstaller
```

Gere o executável:

```powershell
py -3.13 -m PyInstaller --onefile --windowed --name ProjetoMMTPy --add-data "imagens;imagens" main.py
```

O executável será gerado na pasta `dist`.

## Licença

Projeto pessoal.