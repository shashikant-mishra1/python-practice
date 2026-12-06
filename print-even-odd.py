numbers = [7, 10, 15, 20, 6, 8, 55, 15, 29, 27, 18, 30, 2, 52]
even_count = 0
odd_count = 0
for num in numbers:
    if num % 2 ==0:
         even_count +=1
    else:
         odd_count +=1

print("even numbers:",even_count)
print("odd numbers:",odd_count)
       