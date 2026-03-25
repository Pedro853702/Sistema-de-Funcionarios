import Functions as Def
import os
import pandas as pd
from datetime import date, datetime
Hora = datetime.now().time()
Hora= Hora.strftime("%H:%M")
data_hoje = date.today()
data_hoje = str(data_hoje)
data_hoje = data_hoje.split("-")
data_hoje = (f"{data_hoje[2]}/{data_hoje[1]}/{data_hoje[0]}")
Meu_Local = os.path.dirname(os.path.abspath(__file__))
Meu_Local_csv =os.path.join(Meu_Local,"Faltas.csv")
Meu_Local_csv = str(Meu_Local_csv)
Csv_file= pd.read_csv(Meu_Local_csv)
Nome = input("Nome: ")
Def.Bater_Ponto(Hora,data_hoje,Nome,Meu_Local_csv,Csv_file)


