# Bibliotecas = poscotes de  código
# pip install pyautogui
# Passo a passo do seu programa
# Passo 1; entrar no sistema da empresa
# Passo 2: Fazer Login
# Passo 3:abrir a base de dados
# Passo 4: Cadastrar 1 produdo
# Passo 5: Repetir o passo até a lista de produtos

"""
Algumas acções do pyautogui...

pyautogui.click -> clica
pyautogui.write -> escrever um texto
pyautogui.press -> aperta uma tecla
pyautogui.hotkey -> aperta um atalho (hotkey)
"""

import pyautogui
import time
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"
pyautogui.PAUSE = 0.5 #Tempo de pause em cada meio segundo.
pyautogui.press("win")
pyautogui.write("chrome") 
pyautogui.press("enter")
pyautogui.press("tab")

pyautogui.write(f"{link}")
pyautogui.press("enter")
time.sleep(3) 
pyautogui.click(x=1172, y=895)

pyautogui.press("enter")
