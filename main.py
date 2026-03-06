from pprint import pprint
# читаем адресную книгу в формате CSV в список contacts_list
import csv
import re

with open("phonebook_raw.csv", encoding="utf-8") as f:
  rows = csv.reader(f, delimiter=",")
  contacts_list = list(rows)

pprint(contacts_list)

# TODO 1: выполните пункты 1-3 ДЗ
# ваш код

for contact in contacts_list:
    full_name = " ".join(contact[:3]).split()
    contact[0] = full_name[0]
    contact[1] = full_name[1] if len(full_name) > 1 else ""
    contact[2] = full_name[2] if len(full_name) > 2 else ""

pattern = r"(\+7|8)?\s*\(?(\d{3})\)?[\s-]?(\d{3})[\s-]?(\d{2})[\s-]?(\d{2})(\s*\(?(доб.)\s*(\d+)\)?)?"
replacement = r"+7(\2)\3-\4-\5 \7\8"

for contact in contacts_list:
    contact[5] = re.sub(pattern, replacement, contact[5]).strip()

contacts_dict = {}

for contact in contacts_list:
    key = (contact[0], contact[1])

    if key not in contacts_dict:
        contacts_dict[key] = contact
    else:
        stored = contacts_dict[key]
        for i in range(len(contact)):
            if stored[i] == "":
                stored[i] = contact[i]

contacts_list = list(contacts_dict.values())


# TODO 2: сохраните получившиеся данные в другой файл
# код для записи файла в формате CSV
with open("phonebook.csv", "w", encoding="utf-8") as f:
  datawriter = csv.writer(f, delimiter=',')
  # Вместо contacts_list подставьте свой список
  datawriter.writerows(contacts_list)