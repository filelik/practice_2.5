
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
def con():
    c=sqlite3.connect(DB)
    c.execute('CREATE TABLE IF NOT EXISTS drinks(id INTEGER PRIMARY KEY,name TEXT,abv REAL,stock REAL,price REAL)')
    c.execute('CREATE TABLE IF NOT EXISTS cocktails(id INTEGER PRIMARY KEY,name TEXT,recipe TEXT,price REAL)')
    return c
def add_drink():
    with con() as c: c.execute('INSERT INTO drinks(name,abv,stock,price) VALUES(?,?,?,?)',(ask('Название','Vodka'),float(ask('Крепость %','40')),float(ask('Остаток','10')),float(ask('Цена','200')))); ok('Напиток добавлен')
def list_drinks():
    for r in con().execute('SELECT id,name,abv,stock,price FROM drinks'): print(f'{r[0]}. {r[1]} | {r[2]}% | склад {r[3]} | цена {r[4]}')
def restock():
    with con() as c: c.execute('UPDATE drinks SET stock=stock+? WHERE id=?',(float(ask('Количество','1')),ask('ID','1'))); ok('Склад пополнен')
def sell():
    id_=ask('ID напитка','1'); qty=float(ask('Количество','1'))
    with con() as c:
        r=c.execute('SELECT stock,price,name FROM drinks WHERE id=?',(id_,)).fetchone()
        if not r or r[0]<qty: err('Недостаточно на складе'); return
        c.execute('UPDATE drinks SET stock=stock-? WHERE id=?',(qty,id_)); ok(f'Продано {r[2]}, сумма {r[1]*qty}')
def cocktail():
    name=ask('Коктейль','Modern Mix'); recipe=ask('Состав','Vodka:50,Juice:150'); price=float(ask('Цена','350'))
    with con() as c: c.execute('INSERT INTO cocktails(name,recipe,price) VALUES(?,?,?)',(name,recipe,price)); ok('Коктейль сохранен')
def main():
    while True:
        clear(); title('Практика 2.5 — I love drink')
        print('1 Добавить напиток  2 Список  3 Пополнить  4 Продать  5 Коктейль  0 Выход')
        {'1':add_drink,'2':list_drinks,'3':restock,'4':sell,'5':cocktail}.get(ask('Выбор','0'),lambda:exit())(); pause()
if __name__=='__main__': main()
