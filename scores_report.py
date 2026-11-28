# -*- coding: utf-8 -*-
"""
Created on Sat Nov 28 16:26:20 2026

@author: Lina D
"""

records=[]
try:
    with open("score.txt", "r") as file:
        for line in file:
            fields=line.strip().split(",")
            name=fields[0]
            try:
                score=int(fields[1])
                records.append([name, score])
            except ValueError:
                continue
except FileNotFoundError:
    print("File not found.")
    
for record in records:
        if record[0]=="Karim":
            print(record[1])

print(len(records))

updated_records=[]
for record in records:
    name=record[0]
    score=record[1]
    
    
    if name=="Maya":
        score=88
    if name!="Nour":
        updated_records.append([name, score])
        
with open("scores.txt", "w") as file:
    for record in updated_records:
        if record[1]>=60:
            file.write(record[0]+"\n")