import Functions as Def
import os
from datetime import date
import sqlite3 as sql
Meu_Local = os.path.dirname(os.path.abspath(__file__))
Meu_Local_db = os.path.join(Meu_Local,"Banco.sql")
Meu_Local_csv =os.path.join(Meu_Local,"Faltas.csv")
Meu_Local_csv = str(Meu_Local_csv)

data_hoje = date.today()
data_hoje = str(data_hoje)
data_hoje = data_hoje.split("-")
data_hoje = (f"{data_hoje[2]}/{data_hoje[1]}/{data_hoje[0]}")
dados=["Nome",data_hoje]
Csv_file = Def.Conectar_csv(Meu_Local_csv)
Conn, cursor = Def.Conectar_Bd(Meu_Local_db)
Def.AdicionarDia(Csv_file,data_hoje,Meu_Local_csv)

print(Def.Verificar_atrasos(Meu_Local_csv,Csv_file,Conn))
while True:
    print("""
1- Criar Funcionario
2- Deletar Funcionario
3- Buscar Funcionario
4- Checar Funcionario
5- Estatisticas de Funcionario
6- Sair
""")
    Cmd=input(": ")
    if Cmd == "1":
        Nome = input("Nome: ")
        Profissao = input("Profissão: ")
        Salario = input("Salario: ")
        Data_De_Entrada = input("Data de entrada (DD/MM/YYYY): ")
        Horario = input("Horario de entrada (HH:MM): ")
        Def.Criar_Funcionario(Meu_Local_csv,Csv_file,Conn,cursor,Nome,Profissao,Salario,Data_De_Entrada,Horario)
        print("Funcionário cadastrado!")
    elif Cmd == "2":
        Nome = input("Nome para deletar: ")
        Csv_file = Def.Deletar_Funcionario(Csv_file, Meu_Local_csv, Conn, cursor, Nome)
        print("Funcionário removido.")
    elif Cmd == "3":
        Nome=input("Nome: ")
        print(Def.Conferir_Funcionario(cursor,Nome))
    elif Cmd == "4":
        Nome = input("Nome: ")
        Dia= input("Dia: ")
        if Dia == "all" or "":
            Dia = list(Csv_file.columns)
            Dia= Dia[1:]
        for dia in Dia:
            print(f"{dia}: {Def.Checar_funcionario(Meu_Local_csv,Csv_file,Nome,dia)}")
    elif Cmd == "5":
        Nome = input("Nome: ")
        Faltas, Horas_atraso = Def.Estatiscas_Funcionario(Csv_file,Nome,cursor)
        print(f"Dias faltados: {Faltas}")
        Horas_atraso = str(Horas_atraso)
        Horas_atraso = Horas_atraso.split(".")
        try:
            H_a = Horas_atraso[0]
            M_a = Horas_atraso[1]
            if len(M_a) == 1:
                if M_a[0] == "0":
                    pass
                else:
                    M_a = int(M_a)
                    M_a = M_a *10
            M_a = M_a * 0.6
            M_a = str(M_a)
            M_a = M_a.split(".")
            M_a = M_a[0]
            Horas_atraso = (f"{H_a}:{M_a}")
        except:
            Horas_atraso = 0
        print(f"Horas atrasadas: {Horas_atraso}")

    elif Cmd == "6":
        break
    
Conn.close()