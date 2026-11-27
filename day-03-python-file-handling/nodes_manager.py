def add_note():
  str1=input("Enter Something")
  with open("f1.txt",'a') as file:
    file.write(str1+'\n')
def view_notes():
  try:
    with open("f1.txt",'r') as file:
      t1=file.read()
      print(t1)
  except FileNotFoundError:
    print("File Not found")
def clear_notes():
  with open('f1.txt','w')as file:
    pass
  print("Notes Cleared")

  
while True:
  try:
    choice=int(input("Enter 1 for add,2 for viewing and 3 for clearing"))
    if choice==1:
      add_note()
    elif choice==2:
      view_notes()
    elif choice==3:
      clear_notes()
    elif choice==4:
      print("Exiting...")
      break
    else:
      print("Invalid choice")
  except ValueError:
    print("Invalid Input")