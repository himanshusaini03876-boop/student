
marks=[]
while True:
    print("1.add marks")
    print("2.calculate average")
    print("3.find (highest/lowest)")
    print("4.count(pass/fail)")
    print("5.exit")


    choice=int(input("enter your choice"))


    if choice==1:
         m=int(input("enter marks"))
         marks.append(m)
         print("marks added succesfullly")

    elif choice==2:
        if len(marks)==0:
           print("no marks entered")
        else :
             print(sum(marks)/len(marks),"average of marks is:")

    elif choice==3:
        if len(marks)==0:
           print("no marks entered")
        else:
              print(max(marks),min(marks), "highest and lowest of marks is:")

    elif choice==4:
      if len(marks)==0:
           print("no marks entered")
      else:
           pass_count=0
           fail_count=0
           for m in marks:
                result= "pass" if m>=40 else "fail"    
                if result=="pass":
                     pass_count+=1
                else:
                     fail_count+=1
           print("pass", pass_count)
           print("fail",fail_count)          
                         
    else:
       break
