t=int(input())

table=[t*i for i in range(1,11)]

with open("advance_python/table.txt","a") as f:
    f.write(f"Table of {t}:- {table} \n")