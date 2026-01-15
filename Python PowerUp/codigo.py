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
pyautogui.press("enter")
pyautogui.click(x=616, y=472) 
pyautogui.press("enter")
pyautogui.write(f'{link}')
time.sleep(1)
pyautogui.press("enter")
pyautogui.press("tab")
time.sleep(3)
pyautogui.write("pythonimpressionador@gmail.com")
time.sleep(1)
pyautogui.press("tab")
pyautogui.write("sua senha")
pyautogui.press("tab")
pyautogui.press("enter")
time.sleep(2)
import pandas
tabela = pandas.read_csv("produtos.csv")
for linha in tabela.index:
    pyautogui.press("tab")
    codigo = tabela.loc[linha, "codigo"]
    pyautogui.write(codigo)    
    pyautogui.press("tab")
    marca = tabela.loc[linha, "marca"]
    pyautogui.write(marca)
    pyautogui.press("tab")
    tipo = str(tabela.loc[linha, "tipo"]) # Str para formatar como texto, em campos que tenha número
    pyautogui.write(tipo)
    pyautogui.press("tab")
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")
    preco_unitario = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco_unitario)
    pyautogui.press("tab")
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)  
    pyautogui.press("tab")
    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":
        pyautogui.write(obs)
    pyautogui.press("tab")
    pyautogui.press("enter")
    pyautogui.scroll(5000)
