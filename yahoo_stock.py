# main.py
# Домашнее задание.
# Скачайте любой датасет с сайта https://www.kaggle.com/datasets.
# Загрузите набор данных из CSV-файла в DataFrame.
# Выведите первые 5 строк данных, чтобы получить представление о структуре данных.
# Выведите информацию о данных (.info()) и статистическое описание (.describe()).
# Определите среднюю зарплату (Salary) по городу (City) - используйте файл приложенный к дз - dz.csv

# Импортируем pandas
import pandas as pd
from utils import print_section

def run():
    # Загружаем датасет
    df = pd.read_csv("yahooStock.csv")


    # 1. Первые 5 строк
    print_section("Первые 5 строк данных")
    print(df.head())

    # 2. Информация о данных
    print_section("Информация о DataFrame")
    df.info()   # здесь без print, чтобы не выводить лишний None

    # 3. Статистическое описание
    print_section("Статистическое описание")
    print(df.describe())




