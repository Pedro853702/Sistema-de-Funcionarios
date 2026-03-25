import sqlite3 as sql
import os
import pandas as pd
from datetime import date, datetime


Meu_Local = os.path.dirname(os.path.abspath(__file__))
Meu_Local_db = os.path.join(Meu_Local,"Banco.sql")
data_hoje = date.today()
data_hoje = str(data_hoje)
data_hoje = data_hoje.split("-")
data_hoje = (f"{data_hoje[2]}/{data_hoje[1]}/{data_hoje[0]}")
Hora = datetime.now().time()
Hora= Hora.strftime("%H:%M")

def Conectar_csv(Csv):
    csv_file = pd.read_csv(Csv)
    return csv_file

def AdicionarDia(csv_file, data,csv):
    if data_hoje in csv_file.columns:
        pass
    else:
        csv_file[data] = 'Falta'
        csv_file.to_csv(csv, index=False)

def Bater_Ponto(Hora, Dia, Nome, Csv, Csv_file):
    Numero_Linha = Csv_file[Csv_file["Nomes"]==Nome].index[0]
    Csv_file.at[Numero_Linha,Dia] = Hora
    Csv_file.to_csv(Csv, index=False)

def Checar_funcionario(Csv, Csv_file,Nome,Dia):
    if Dia == "":
        Dia = data_hoje
    Numero_Linha = Csv_file[Csv_file["Nomes"]==Nome].index[0]
    Horas = Csv_file.at[Numero_Linha,Dia]
    return Horas



def Conectar_Bd(Db):
    Conn = sql.connect(Db)
    Cursor = Conn.cursor()
    return Conn, Cursor 

def Criar_Tabela(Cursor):
    Cursor.execute("""
CREATE TABLE funcionario(
            nome TEXT NOT NULL,
            profissao TEXT NOT NULL,
            salario INTEGER NOT NULL,
            Data DATE NOT NULL,
            Horario TEXT NOT NULL
               )
"""
)



def Criar_Funcionario(Csv , Csv_file, Conn, Cursor, nome, profissao, salario, date_entrada,Horario):
    if date_entrada == "":
        date_entrada = data_hoje
    Cursor.execute("""
INSERT INTO funcionario (nome, profissao, salario, data, Horario) VALUES(?,?,?,?,?)
""",(nome,profissao,salario,date_entrada,Horario))
    Conn.commit()
    Csv_file.loc[len(Csv_file)] = [nome] + (['Falta'] * (len(Csv_file.columns)-1))
    Csv_file.to_csv(Csv, index=False)


def Verificar_atrasos(Csv , Csv_file, Conn):


    Conn.row_factory = sql.Row
    Cursor = Conn.cursor()
    Cursor.execute("SELECT nome, Horario FROM funcionario")
    Nome = [dict(row) for row in Cursor.fetchall()]
            
    resultado=[]
    for Pessoa in Nome:
        Pessoa_nome = Pessoa["nome"]
        Pessoa_horario_str = Pessoa["Horario"]
        if Pessoa_nome not in Csv_file["Nomes"].values:
            continue
        Numero_Linha = Csv_file[Csv_file["Nomes"]==Pessoa_nome].index[0]
        Horas_str = Csv_file.at[Numero_Linha,data_hoje]
        Pessoa_horario = Pessoa_horario_str.split(":")
        Pessoa_horario_hora = int(Pessoa_horario[0])
        Pessoa_horario_min = int(Pessoa_horario[1])
        Pessoa_horario = Pessoa_horario_hora + Pessoa_horario_min/60
        try:
            Horas_split = Horas_str.split(":")
            Horas_Hora = int(Horas_split[0])
            Horas_Min = int(Horas_split[1])
            Horas = Horas_Hora + Horas_Min/60
        except:
            Horas="Faltou"
        if Horas == "Faltou":
                resultado.append(Pessoa_nome + " Ainda não veio")
        elif Horas > Pessoa_horario:
                resultado.append(Pessoa_nome + " Chegou as " + Horas_str)
    return "\n".join(resultado)
    
def Estatiscas_Funcionario(csv_file,Nome,Cursor):
    dias_faltados = 0
    horas_atrasadas = 0
    Cursor.execute("SELECT Horario FROM funcionario WHERE nome = ?", (Nome,))
    resultado = Cursor.fetchone()
    if not resultado:
        return 0, 0 
    p_h, p_m = map(int, resultado[0].split(":"))
    horario_esperado = p_h + p_m/60

    colunas_dias = [c for c in csv_file.columns if c != "Nomes"]
    dados_funcionario = csv_file.loc[csv_file["Nomes"] == Nome, colunas_dias]

    if dados_funcionario.empty:
        return 0, 0
    for dia in colunas_dias:
        valor = dados_funcionario.iloc[0][dia]
        
        if valor == "Falta":
            dias_faltados += 1
        elif isinstance(valor, str) and ":" in valor:
            h, m = map(int, valor.split(":"))
            hora_marcada = h + m/60
            
            if hora_marcada > horario_esperado:
                horas_atrasadas += (hora_marcada - horario_esperado)
        
    return dias_faltados, horas_atrasadas


def Deletar_Funcionario(Csv_file, Csv, Conn, Cursor, nome):

    Csv_file = Csv_file[Csv_file['Nomes'] != nome]
    Csv_file.to_csv(Csv, index=False)
    Cursor.execute("DELETE FROM funcionario WHERE nome = ?", (nome,))
    Conn.commit()
    return Csv_file

def Conferir_Funcionario(Cursor, nome):
    Cursor.execute(("SELECT * FROM funcionario WHERE nome=?"),(nome,))
    resultado_2=Cursor.fetchone()
    if resultado_2:
        resultado=f"""
Nome: {resultado_2[0]}
Profissão: {resultado_2[1]}
Salario: {str(resultado_2[2])}
Data de entrada: {resultado_2[3]}
Horario de chegada: {resultado_2[4]}
"""
    else:
        resultado="Funcionario não encontrado"
    return resultado