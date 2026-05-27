# for i in range (10):
#     if i == 8 :
#         continue
#     print(i , end = " ")

# in ra bảng cửu chương 1


# multiplication_table_number = 1
# for i in  range(1,11):
#     bangcuuchuong1 = multiplication_table_number * i
#     print(f"{multiplication_table_number} x {i} = {bangcuuchuong1}")
    
for multiplication_table_number in range(1,11): 
    for i in  range(1,11):
        bangcuuchuong = multiplication_table_number * i
        print(f"{multiplication_table_number} x {i} = {bangcuuchuong}")
    print("\n")
    