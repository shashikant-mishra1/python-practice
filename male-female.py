genders = ["Male" , "Female", "Male" , "Female", "Male" , "Female", "Male" , "Female", "Female"]

boys_in_list = 0
girls_in_list = 0
for gender in genders:
    if gender == "Male":
        boys_in_list +=1
    else:
        girls_in_list +=1

print("Total Boys:",boys_in_list)      
print("Total Girls:",girls_in_list)    