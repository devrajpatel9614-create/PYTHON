#FILE HANDLING

# open("devraj." )
# r a w x--read append write create
     
from pathlib import Path
name=input("please tell your file name:")
data=input("what u want to write in your file:")

p=Path(name)
if p.exists():
    print("sorry this file already exists")
else:
    file=open(p,"w")
    file.write(data)



# "a" is used for appending and "w" is used for overwriting --jo pehle ka likha hai use remove karke new kuch likh dega
file=open("goa.py","a")
file.write("we also see many foreigners and had a great chat with  team")







