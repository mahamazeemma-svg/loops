#please enter a word or sentence
string = input("enter your string amount: ")

string2 = ('')
for i in string:
    string2 = i+string2

print(" origanl string: ",string)
print("revese string: ",string2)