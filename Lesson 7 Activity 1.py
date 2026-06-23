illnes_cause = input("did ypu have any illness cause? (Y/N):") .strip().upper()

if illnes_cause== "Y" : 
    print("you are allowed")
else: 
    atten= int(input("enter the attendance of the student:"))

    if atten>= 75:
      print("allowed")
    else:
      print("not allowed")