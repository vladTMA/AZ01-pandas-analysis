# dz_salary.py
import pandas as pd
from utils import print_section

def run():
    # Загружаем датасет dz.csv
    dz = pd.read_csv("dz.csv")


    print_section("Средняя зарплата по городам")
    print(dz.groupby("City")["Salary"].mean())


    # Строки для изучения материала урока

    # df['Text'] = [new for new in range(29)]

    #df.drop("Text", axis=1, inplace=True)

    # print(df.columns)