marks1=int(input("enter Marks:"))
marks2=int(input("enter Marks:"))
marks3=int(input("enter Marks:"))
# check for total percentage
total_percentage=(marks1+marks2+marks3)/3
if(total_percentage>=40 and marks1>=33 and marks2>=33 and marks3>=33):
    print("you are pass",total_percentage)
else:
    print("fail",total_percentage)