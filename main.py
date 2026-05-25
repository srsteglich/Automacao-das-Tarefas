import pyautogui
import time
from datetime import date

pyautogui.PAUSE = 1  # Pausa de 1 segundo entre as ações
# Função encontrar e maximizar o Chrome

def max_chrome():
    pyautogui.press('win')  # Abrir o menu iniciar
    time.sleep(2)  # Esperar o menu iniciar
    pyautogui.write('google chrome')  # Chama o Chrome
    pyautogui.press('enter')  # Pressionar Enter para abrir o Chrome
    time.sleep(2)  # Esperar o navegador abrir

    # Informar se a janela do Chrome não estiver maximizada, então maximiza-se
    if not pyautogui.getActiveWindow().isMaximized:
        pyautogui.hotkey('win', 'up')  # Maximizar a janela ativa

# Chama a função para executar o Chrome e se maximizar o Chrome
max_chrome()
pyautogui.hotkey('ctrl', 'l')  # Ir na barra de endereços
# Digitar o endereço do meu RH
pyautogui.write(
    'https://nome_do_site.com.br/FrameHTML/web/app/RH/PortalMeuRH/#/home')
pyautogui.press('enter')
time.sleep(6)  # Espera carregar o site do meu RH
pyautogui.press('enter')
time.sleep(6)  # Espera a página de login carregar
pyautogui.moveTo(x=350, y=530, duration=2)  # Coordenadas do Ponto
pyautogui.click()
time.sleep(2)  # Espera a página carregar
pyautogui.moveTo(x=350, y=690, duration=2)  # Coordenadas do Solicitar abono"
pyautogui.click()  # Clica para abrir a página de abono
time.sleep(2)  # Espera a página de ponto carregar

pyautogui.moveTo(x=1600, y=450, duration=2)  # Coordenadas no Novo Abono
pyautogui.click()  # Clicar no Novo Abono
pyautogui.moveTo(x=500, y=520, duration=2)  # Coordenadas no Tipo de Abono
pyautogui.click()
time.sleep(1)
pyautogui.write('H')  # Digitar a letra inicial do H
pyautogui.press('enter')
time.sleep(1)

# Data Inicial
pyautogui.moveTo(x=530, y=660, duration=2)  # Coordenadas Data Inicial
pyautogui.click()
hoje = date.today()
# Obter data atual no formato brasileiro (DD/MM/YYYY)
hoje_formato = hoje.strftime("%d/%m/%Y")
pyautogui.write(hoje_formato)
pyautogui.press('enter')

# Data Final
pyautogui.moveTo(x=1200, y=660, duration=2)  # Coordenadas Data Final
pyautogui.click()
pyautogui.write(hoje_formato)
pyautogui.press('enter')

# Hora Inicial: clicar e escrever 08:00
pyautogui.moveTo(x=530, y=790, duration=2)  # Coordenadas Hora Inicial
pyautogui.click()
pyautogui.write("08:00")
pyautogui.press('enter')

# Hora Final: clicar e escrever 17:30
pyautogui.moveTo(x=1200, y=790, duration=2)  # Coordenadas Hora Final
pyautogui.click()
pyautogui.write("17:30")
pyautogui.press('enter')

# Descer a tela para ir o quadro Justificativa
pyautogui.scroll(-500)  # Rola para baixo
# Ir na Justificativa e escrever Home Office
pyautogui.moveTo(x=530, y=580, duration=2)
pyautogui.click()
pyautogui.write('Home Office')

# Ir no Botão Salvar e clicar
pyautogui.moveTo(x=1550, y=920, duration=2)  # Coordenadas no Botão Salvar

