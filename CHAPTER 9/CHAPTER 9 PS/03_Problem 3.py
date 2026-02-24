def generateTable(n):
    table = ""
    for i in range(1, 11):
        table += f"{n} X {i} = {n*i}\n"
    
    with open(f"tables/table_{n}.txt", "w") as f:
        f.write(table)


for i in range(2, 21):
    generateTable(i)





#     EXTRA FOR MY PRACTICE.....
# def generatetable(n):
#     table = ""
#     for i in range(1 , 11):
#         table += f"{n} * {i} = {n*i}\n"
#     with open(f"tables/table_{n}.txt" , "w") as f:
#         f.write(table)   

# for i in range(2 , 21):
#     generatetable(i)         


#    EXTRA FOR MY PRACTICE.....
# def generateTable(n):
#     table = ""
#     for i in range(1 , 11):
#         table +=f"{n} * {i} = {n * i}\n"
#     with open(f"tables/tables_{n}.txt" , "w") as f:
#         f.write(table)

# for i in range(2,11):
#     generateTable(i)    
