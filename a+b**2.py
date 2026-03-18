with open("input.txt", "r", encoding="utf-8") as file:
    a, b = [int(i) for i in file.readline().split()]#считать не из ввода, а из input.txt 
    
with open("output.txt", "w") as file:#создать, если нет. при повтором запуске стирать ранее написанное
    file.write(str(a+b**2))