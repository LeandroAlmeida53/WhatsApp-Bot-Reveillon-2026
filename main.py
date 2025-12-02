import os
from dotenv import load_dotenv
import pyautogui
import time
import pyperclip
import pandas as pd
from datetime import datetime
import subprocess
import random

# Carrega as variáveis do .env
load_dotenv()

# Agora pega do .env (seguro!)
IMG_PATH = os.getenv("IMG_PATH")
LOG_PATH = os.getenv("LOG_PATH")
CLIENTS_FILE = os.getenv("CLIENTS_FILE")

# Verifica se carregou (evita erro bobo)
if not all([IMG_PATH, LOG_PATH, CLIENTS_FILE]):
    print("ERRO: Configure o arquivo .env corretamente!")
    exit()

os.makedirs(LOG_PATH, exist_ok=True)
timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")

# variações pra mensagem não ficar tudo igual
saudacoes = [
    "Oi, {nome}! 😊",
    "Opa, {nome}! Tudo bem? 😄",
    "E aí, {nome}! Beleza? 😎",
    "Olá, {nome}! Como vai? 🌟",
    "Oiê, {nome}! Boa energia pra você! 🚀"
]

aberturas = [
    "Boa notícia pra fechar 2025 com tudo!",
    "Tenho uma super notícia pra você fechar o ano em grande estilo!",
    "2025 merece um final épico, né? Olha só essa novidade!",
    "Que tal fechar 2025 com uma viagem inesquecível?",
    "Prepare-se: chegou a hora de planejar a virada dos sonhos!"
]

promocoes = [
    "PROMOÇÃO RELÂMPAGO – SÓ 10 VAGAS!!!",
    "ÚLTIMAS 10 POLTRONAS COM DESCONTO INSANO!",
    "CORRE QUE SÃO SÓ 10 LUGARES COM ESSE PREÇO!",
    "OFERTA POR TEMPO LIMITADO – APENAS 10 VAGAS!",
    "SÓ HOJE: 10 POLTRONAS COM PREÇO DE LANÇAMENTO!"
]

chamadas = [
    "Quer garantir a sua? Responde aqui agora mesmo ou me chama no zap que já separo a poltrona no seu nome! ⏳",
    "Bora garantir seu lugar? Me responde aqui ou chama no zap que eu reservo pra você agora! 🏃‍♂️",
    "Quer ficar de fora? Não né? Me chama agora que eu guardo sua poltrona! 🔥",
    "Corre pra não perder! Me responde aqui que eu já reservo no seu nome! ⏰",
    "Sua poltrona tá te esperando! Responde aqui ou me chama que eu separo agora mesmo! 💺"
]

fechamentos = [
    "Te vejo na virada mais épica da sua vida? 🎉🏖️🔥",
    "Topa curtir a virada em Copacabana comigo? Vai ser lendário! 🎆",
    "Bora fazer parte dessa virada histórica no Rio? Te espero lá! 🏖️✨",
    "2026 começa em Copacabana… e você vai estar lá? Eu conto com você! 🎇",
    "Que tal começar 2026 com o pé direito (e na praia)? Vem com a gente! 🌅"
]

despedidas = ["Abraço!", "Grande abraço!", "Abraço forte!", "Te espero, hein! 🚀", "Bora pro Rio! 🚌✨"]

def monta_mensagem(nome):
    s = random.choice(saudacoes).format(nome=nome)
    a = random.choice(aberturas)
    p = random.choice(promocoes)
    c = random.choice(chamadas)
    f = random.choice(fechamentos)
    d = random.choice(despedidas)

    return f"""{s}
{a}
RÉVEILLON 2026 NO RIO DE JANEIRO
Saída de Juiz de Fora → Copacabana
Ônibus TOP: Marcopolo Paradiso G8 Double Decker Executivo/Leito

* Ar condicionado geladinho
* Banheiro a bordo
* Tomada USB em TODAS as poltronas
* Apoio de pernas
* Manta e travesseiro (disponíveis apenas nas poltronas leito – andar inferior)
* Geladeira com água mineral e lanche (em breve divulgamos o cardápio)
* Wi-Fi durante todo o trajeto

Ida: 31/12/2025 (quarta-feira)
Saída de Juiz de Fora: 11h30
Previsão de chegada no Rio: 14h30
Desembarque: Shopping RioSul (perto de Copacabana)
Volta: 01/01/2026 (quinta-feira)
Embarque: Posto 3 – Praia de Copacabana (Av. Atlântica, próximo à Rua Siqueira Campos)
{p}
De R$ 300,00 por apenas R$ 219,90 à vista (ou parcelado)
Poltronas disponíveis: de 25 a 34 (andar superior – executivo)
{c}
{f}
{d}"""

# logs simples em txt (muito mais humano)
def grava_log(texto):
    with open(os.path.join(LOG_PATH, f"log_{timestamp}.txt"), "a", encoding="utf-8") as f:
        f.write(f"[{datetime.now().strftime('%H:%M:%S')}] {texto}\n")

def grava_status(nome, tel, status):
    arquivo = "enviados.txt" if "Enviada" in status else "nao_enviados.txt"
    with open(os.path.join(LOG_PATH, arquivo), "a", encoding="utf-8") as f:
        f.write(f"{nome} | {tel} | {status} | {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

# início
if not os.path.exists(CLIENTS_FILE):
    print("Base de contatos não encontrada!")
    exit()

df = pd.read_excel(CLIENTS_FILE)
primeira_vez = True
grava_log("Bot iniciado - Réveillon 2026")

for i, linha in df.iterrows():
    nome_completo = str(linha['Nome do Cliente']).strip()
    partes = nome_completo.split()
    primeiro_nome = partes[0]
    if len(partes) > 1:
        if partes[1].lower() in ['de', 'da', 'do', 'dos', 'das'] and len(partes) > 2:
            primeiro_nome += f" {partes[1]} {partes[2]}"
        else:
            primeiro_nome += f" {partes[1]}"

    tel = str(linha['Telefone'])
    link = str(linha['WhatsApp Link'])

    grava_log(f"Processando: {primeiro_nome} - {tel}")

    # abre o Edge só na primeira vez
    if primeira_vez:
        pyautogui.hotkey('win', 'r')
        pyautogui.write('msedge')
        pyautogui.press('enter')
        time.sleep(8)
        primeira_vez = False
    else:
        pyautogui.hotkey('alt', 'tab')
        time.sleep(1.5)
        pyautogui.hotkey('ctrl', 'l')
        time.sleep(0.5)
        pyautogui.hotkey('ctrl', 'a')
        pyautogui.press('delete')
        time.sleep(1)

    # procura barra de endereço
    barra = None
    for _ in range(12):
        barra = pyautogui.locateOnScreen(os.path.join(IMG_PATH, "address_bar.png"), confidence=0.7)
        if barra:
            break
        time.sleep(2)
    if not barra:
        grava_log(f"Barra de endereço não encontrada - {primeiro_nome}")
        continue

    pyautogui.click(pyautogui.center(barra))
    pyperclip.copy(link)
    pyautogui.hotkey('ctrl', 'v')
    pyautogui.press('enter')
    time.sleep(7)

    # botão ABRIR
    botao_abrir = None
    for _ in range(15):
        botao_abrir = pyautogui.locateOnScreen(os.path.join(IMG_PATH, "open_button.png"), confidence=0.82)
        if botao_abrir:
            break
        time.sleep(2)
    if not botao_abrir:
        grava_log(f"Botão ABRIR não encontrado - {primeiro_nome}")
        grava_status(primeiro_nome, tel, "Não enviado - botão abrir sumiu")
        continue

    pyautogui.click(pyautogui.center(botao_abrir))
    time.sleep(8)

    # verifica popup "número não tem whatsapp"
    ok_encontrado = False
    for _ in range(8):
        try:
            ok = pyautogui.locateOnScreen(os.path.join(IMG_PATH, "ok_button.png"), confidence=0.75)
            if ok:
                pyautogui.click(pyautogui.center(ok))
                grava_log(f"OK clicado - {primeiro_nome} não tem WhatsApp")
                grava_status(primeiro_nome, tel, "Não enviado - sem WhatsApp")
                ok_encontrado = True
                break
        except:
            pass
        time.sleep(1)

    if ok_encontrado:
        time.sleep(2)
        pyautogui.hotkey('ctrl', 'l')
        continue

    # envia mensagem
    mensagem = monta_mensagem(primeiro_nome)
    pyperclip.copy(mensagem)
    time.sleep(0.5)

    campo_msg = None
    for _ in range(20):
        campo_msg = pyautogui.locateOnScreen(os.path.join(IMG_PATH, "mensagem_field.png"), confidence=0.85)
        if campo_msg:
            break
        time.sleep(2)

    if not campo_msg:
        grava_log(f"Campo de mensagem não encontrado - {primeiro_nome}")
        grava_status(primeiro_nome, tel, "Não enviada - campo sumiu")
        continue

    pyautogui.click(pyautogui.center(campo_msg))
    time.sleep(0.6)
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(0.8)
    pyautogui.press('enter')
    time.sleep(0.8)
    pyautogui.press('esc')
    pyautogui.press('esc')

    grava_log(f"Enviado com sucesso para {primeiro_nome}")
    grava_status(primeiro_nome, tel, "Enviada")

    time.sleep(5)

# finalização
grava_log("Bot finalizado com sucesso!")
pyautogui.alert("Terminou tudo!\nConfere os logs na pasta.", "Pronto!")
subprocess.run("taskkill /IM msedge.exe /F", shell=True)