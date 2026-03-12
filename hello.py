import datetime
import sys

print("Imie: Denys Mulchenko")

current_date = datetime.datetime.now()
print("Data: ", current_date.strftime("%Y-%m-%d %H:%M:%S"))

print("Wersja Pythona: ", sys.version)