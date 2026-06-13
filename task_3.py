
# -*- coding: utf-8 -*-
import os, sys
RESET="\033[0m"; BOLD="\033[1m"; CYAN="\033[96m"; GREEN="\033[92m"; YELLOW="\033[93m"; RED="\033[91m"; DIM="\033[2m"
def clear(): os.system('cls' if os.name=='nt' else 'clear')
def title(t):
    print(CYAN+BOLD+"╔"+"═"*(len(t)+4)+"╗")
    print("║  "+t+"  ║")
    print("╚"+"═"*(len(t)+4)+"╝"+RESET)
def ok(t): print(GREEN+"✓ "+str(t)+RESET)
def warn(t): print(YELLOW+"! "+str(t)+RESET)
def err(t): print(RED+"✗ "+str(t)+RESET)
def ask(prompt, default=None):
    val=input(CYAN+prompt+(f' [{default}]' if default is not None else '')+': '+RESET).strip()
    return val if val else default
def pause(): input(DIM+'Нажмите Enter...'+RESET)

import sqlite3
DB='practice.db'
def init():
    c=sqlite3.connect(DB); c.execute('CREATE TABLE IF NOT EXISTS rates(code TEXT PRIMARY KEY, name TEXT, rate REAL)'); c.commit(); return c
def set_rate():
    with init() as c: c.execute('REPLACE INTO rates(code,name,rate) VALUES(?,?,?)',(ask('Код','USD').upper(),ask('Название','Dollar'),float(ask('Курс к RUB','90')))); ok('Курс сохранен в БД')
def convert():
    c=init(); code=ask('Код валюты','USD').upper(); amount=float(ask('Сумма','10')); r=c.execute('SELECT rate FROM rates WHERE code=?',(code,)).fetchone()
    print(f'{amount} {code} = {amount*r[0]:.2f} RUB' if r else 'Курс не найден')
def list_():
    for r in init().execute('SELECT code,name,rate FROM rates'): print(f'{r[0]} | {r[1]} | {r[2]} RUB')
def main():
    while True:
        clear(); title('Практика 2.5 — Валюты на SQLite')
        print('1 Добавить/изменить курс  2 Конвертировать  3 Список  0 Выход')
        {'1':set_rate,'2':convert,'3':list_}.get(ask('Выбор','0'),lambda:exit())(); pause()
if __name__=='__main__': main()
