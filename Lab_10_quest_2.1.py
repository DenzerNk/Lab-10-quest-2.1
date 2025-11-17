import numpy as np
import matplotlib.pyplot as plt 
import csv
filename = 'gdp_data Ua-USA.csv'
years_list = []
gdp_ukraine = []
gdp_usa = []
data_series_name = ""
try:
    with open(filename, mode='r', encoding='utf-8') as f:
        reader = csv.reader(f)
        header = next(reader)
        year_columns = {}
        for i, col_name in enumerate(header):
            if '[YR' in col_name:
                try:
                    year = int(col_name.split(' ')[0])
                    years_list.append(year)
                    year_columns[i] = year
                except ValueError:
                    continue
        for row in reader:
            if not row or row[0] == '' or 'Data from database' in row[0]:
                continue           
            country_name = row[0]
            if not data_series_name:
                data_series_name = row[2]
            data_list_for_country = []
            for i, value in enumerate(row):
                if i in year_columns:
                    try:
                        data_list_for_country.append(float(value))
                    except ValueError:
                        data_list_for_country.append(np.nan)         
            if country_name == 'Ukraine':
                gdp_ukraine = data_list_for_country
            elif country_name == 'United States':
                gdp_usa = data_list_for_country
    print(f"Дані успішно зчитано. Показник: {data_series_name}")
    print(f"Знайдено {len(years_list)} років (від {years_list[0]} до {years_list[-1]}).")
except FileNotFoundError:
    print(f"Файл '{filename}' не знайдено!")
    exit()
except Exception as e:
    print(f"Помилка при читанні CSV: {e}")
    exit()
print("\nМалюю графік")
plt.figure(figsize=(12, 6))
plt.plot(years_list, gdp_ukraine, label='Ukraine', color = "blue") 
plt.plot(years_list, gdp_usa, label='United States', color = "red") 
plt.title(data_series_name, fontsize=15)
plt.xlabel('Year', fontsize=12, color='red')
plt.ylabel('Indicator (US$)', fontsize=12, color='red')
plt.legend()
plt.grid(True)
plt.savefig('double grafh.png')
print("Графік збережено у файл 'double grafh.png'")