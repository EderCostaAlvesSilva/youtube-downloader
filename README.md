---

# 🎬 YouTube Downloader

Aplicativo desktop moderno para baixar vídeos e áudios do YouTube, com interface **PyQt6** e tema **Material Design**.

---

## Funcionalidades

* **Download de Vídeos (MP4)** — baixa vídeos com áudio em alta qualidade
* **Download de Áudio (MP3)** — extrai áudio em 192 kbps
* **Interface Moderna** — tema Material Design
* **Barra de Progresso** — acompanha o progresso do download em tempo real
* **Threading** — downloads não travam a interface
* **Docker Ready** — execute em qualquer sistema via container

---

## Tecnologias

* **Python 3.11+**
* **PyQt6** — interface gráfica
* **yt-dlp** — biblioteca para download do YouTube
* **qt-material** — temas modernos para PyQt
* **FFmpeg** — merge e conversão de áudio/vídeo (necessário para MP3)
* **Docker** — containerização

> **Sobre o FFmpeg:**
>
> * Necessário sempre que você extrair áudio ou mesclar vídeo + áudio.
> * Sem FFmpeg, apenas downloads crus de vídeo funcionam.
> * [Baixe o FFmpeg](https://ffmpeg.org/download.html) e adicione ao PATH do sistema.

---

## Pré-requisitos

### Local

* Python 3.11+
* FFmpeg instalado e disponível no PATH
* pip

### Docker

* Docker instalado

---

## Instalação

### Local

```bash
# Clonar repositório
git clone https://github.com/EderCostaAlvesSilva/youtube-downloader.git
cd youtube-downloader

# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

# Instalar dependências
pip install -r requirements.txt
```

### Docker

```bash
# Build da imagem
docker build -t youtube-downloader .

# Executar container
docker run -v $(pwd)/downloads:/app/downloads youtube-downloader
```

---

## Como Usar

1. Abra a aplicação:

```bash
python main.py
```

2. Cole o link do vídeo ou playlist do YouTube no campo **Link**
3. (Opcional) Digite um **título customizado**
4. Escolha o formato:

   * **MP4** — vídeo com áudio
   * **MP3** — apenas áudio (necessário FFmpeg)
5. Clique em **Baixar**
6. O arquivo será salvo em:

   * Vídeos: `./downloads/video/`
   * Áudio: `./downloads/audio/`

---

## Gerando Executável (Windows)

Para criar um **exe único** sem console:

```bash
pyinstaller --onefile --noconsole main.py --add-data "frame.ui;."
```

* `--onefile` → gera um único exe
* `--noconsole` → apenas a interface, sem console
* `--add-data "frame.ui;."` → inclui o arquivo UI no exe

> Arquivos Python como `dowload.py`, `worker.py` e `frame_ui.py` são incluídos automaticamente, pois são importados no código.

O exe final ficará em `dist/main.exe`.

---

## Estrutura do Projeto

```
youtube-downloader/
├── main.py          # Inicializa a aplicação PyQt6
├── dowload.py       # Lógica de download com yt-dlp
├── worker.py        # Thread worker para downloads assíncronos
├── frame_ui.py      # Interface gerada pelo Qt Designer
├── frame.ui         # Arquivo de design da interface
├── requirements.txt # Dependências Python
├── Dockerfile       # Configuração Docker
├── downloads/       # Saída dos downloads
└── README.md        # Este arquivo
```

---

## Técnicas e Funcionalidades

* **Interface responsiva** com threads (não trava durante downloads)
* **Tratamento de erros** claro na barra de status
* **Suporte a playlists** do YouTube
* **Título personalizável** para os arquivos
* **Barra de progresso** atualizada em tempo real

---

## Troubleshooting

### FFmpeg não encontrado

* Instale FFmpeg e adicione ao PATH.
* Sem FFmpeg, downloads MP3 ou merge de vídeo falharão.

### Módulo não encontrado

```bash
pip install -r requirements.txt --force-reinstall
```

### Download falha

* Verifique a internet
* Teste outro vídeo
* Confirme que o vídeo não é privado ou bloqueado

---
