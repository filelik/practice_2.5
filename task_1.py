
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

import sqlite3, json
DB='practice.db'
class Student:
    def __init__(self,first,last,middle,grp,marks): self.first=first; self.last=last; self.middle=middle; self.grp=grp; self.marks=marks
    @property
    def avg(self): return sum(self.marks)/len(self.marks)
def db():
    con=sqlite3.connect(DB); con.execute('CREATE TABLE IF NOT EXISTS students(id INTEGER PRIMARY KEY, first TEXT,last TEXT,middle TEXT,grp TEXT,marks TEXT)'); return con
def add():
    s=Student(ask('Имя','Иван'),ask('Фамилия','Иванов'),ask('Отчество','Иванович'),ask('Группа','ИС-21'),[int(x) for x in ask('4 оценки через пробел','5 4 5 4').split()[:4]])
    with db() as con: con.execute('INSERT INTO students(first,last,middle,grp,marks) VALUES(?,?,?,?,?)',(s.first,s.last,s.middle,s.grp,json.dumps(s.marks)))
    ok('Студент добавлен')
def all_():
    for r in db().execute('SELECT id,first,last,middle,grp,marks FROM students'): print(r[0],r[2],r[1],r[4],json.loads(r[5]))
def one():
    id_=ask('ID','1'); r=db().execute('SELECT first,last,middle,grp,marks FROM students WHERE id=?',(id_,)).fetchone()
    if not r: err('Не найден'); return
    s=Student(*r[:4],json.loads(r[4])); print(f'{s.last} {s.first} {s.middle}, группа {s.grp}, средний балл {s.avg:.2f}')
def edit():
    id_=ask('ID','1'); first=ask('Новое имя','Петр');
    with db() as con: con.execute('UPDATE students SET first=? WHERE id=?',(first,id_)); ok('Обновлено')
def delete():
    with db() as con: con.execute('DELETE FROM students WHERE id=?',(ask('ID','1'),)); ok('Удалено')
def avg_group():
    grp=ask('Группа','ИС-21'); vals=[]
    for (m,) in db().execute('SELECT marks FROM students WHERE grp=?',(grp,)): vals += json.loads(m)
    print('Средний балл группы:', round(sum(vals)/len(vals),2) if vals else 'нет данных')
def main():
    while True:
        clear(); title('Практика 2.5 — Студенты')
        print('1 Добавить  2 Все  3 Один  4 Редактировать  5 Удалить  6 Средний группы  0 Выход')
        {'1':add,'2':all_,'3':one,'4':edit,'5':delete,'6':avg_group}.get(ask('Выбор','0'),lambda:exit())(); pause()
if __name__=='__main__': main()
