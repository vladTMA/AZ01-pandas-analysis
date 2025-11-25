# training.py
import pandas as pd
from utils import print_section


def run():
    # Загружаем датасет dz.csv
    df = pd.read_csv("hh.csv")

    # Добавление столбца
    df["Text"] = range(len(df))
    print_section("После добавления столбца Text")
    print(df.head())

    # Удаление столбца
    df.drop("Text", axis=1, inplace=True)
    print_section("После удаления столбца Text")
    print(df.head())

    df.info()

    # Фильтрация
    if "Age" in df.columns:
        print_section("Фильтрация Age > 30")
        print(df[df["Age"] > 30])
    else:
        print_section("Фильтрация невозможна — нет столбца Age")