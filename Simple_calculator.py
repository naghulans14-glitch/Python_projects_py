A=int(input("Enter the First Number:")) #input statement of value 1
B=int(input("Enter the Second Number:"))##input statement of value 2
print("Choose operation:,+,-,*,/,%") #let the user choose the operation
oo=input("Enter your choice:")      #the user can enter their choice
if oo=="+":                       #elif ladder for mutliple statements
   print("Addition:",A+B)
elif oo=="-":
   print("Subraction:",A-B)
elif oo=="*":
   print("Multiplication:",A*B)
elif oo=="/":
   print("Division:",A/B)
elif oo=="%":
   print("Percentage:",A/B*100)
else:
   print("Invalid Operation") 
