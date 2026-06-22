

# import os
# from pathlib import Path

# def createfolder():
#     name=input("please tell your folder name")
#     p=Path(name)
#     if not p.exists():
#         p.mkdir()
#     else:
#         print("folder name already exists")



# def listingfoldersandfile():
#     p=Path('')
#     items=list(p.rglob('*'))
#     for i,v in enumerate(items):
#         print(f"{i+1}:{v}")


# def updatingfolder():
#     listingfoldersandfile()
#     oname=input("which folder you want to update:")
#     old_p=Path(oname)
#     if old_p.exists():
#         n_name=input("tell folder new name:")
#         new_p=Path(n_name)
#         if not new_p.exists:
#             old_p.rename(new_p)
#         else:
#             print("this name folder already exists")
#     else:
#         print("no such folder name exists")



# def deletefolder():
#     listingfoldersandfile()
#     name=input("which folder you want to delete")
#     p=Path(name)
#     if p.exists():
#         p.rmdir()
#     else:
#         print("no such folder exists:")



# def createfile():
#     name=input("tell your file name with extension:-")
#     p=Path(name)
#     if not p.exists():
#         with open(p,"w") as file:
#             data=input("what you want to write inside:-")
#             file.write(data)
#             print("created successful")

#     else:
#         print("this file alredy exists")


# def readfile():
#     listingfoldersandfile()
#     name=input("which file you want to read write with extension:-")
#     p=Path(name)
#     if p.exists and p.is_file():
#         with open(p,'r') as file:
#             print(file.read())
#         print("file read succeseeful")
#     else:
#         print("no such file exists")


# def updatefile():
#     listingfoldersandfile()
#     name=input("which file you want to update")
#     p=Path(name)
#     if p.exists and p.is_file():
#         print("press 1 for updating a file name:-")
#         print("press 2 for overwriting the content:-")
#         print("press 3 for appending in file:-")
#         check=int(input("tell your response:-"))
#         if check==1:
#             new_name=input("tell your name:-")
#             new_p=Path(name)
#             if not new_p.exists():
#                 p.rename(new_p)
#                 print("name updated successfully")
#             else:
#                 print("this name already exists")

#         if check==2:
#             with open(p,'w') as file:
#                 data = input("what you want to overwrite:-")
#                 print("updated successfullly")
        
        
#         if check==3:
#             with open(p,'a') as file:
#                 data = input("what you want to overwrite:-")
#                 file.write(" "+data)
#                 print("updated succssfullly")
#     else:
#         print("no such file exits:-")


# def deletefile():
#     listingfoldersandfile()
#     name=input("tell which file you want to delete")
#     p=Path(name)
#     if p.exists() and p.is_file():
#         os.remove(p)
#         print("file deleted successfully ")
#     else:
#         print("no such file exists")


# while True:
#     print("press 1 for creating a folder")
#     print("press 2  for listing files and  folder")
#     print("press 3 for updating  a folder name")
#     print("press 4 for deleting a folder")
#     print("press 5 for creating a files")
#     print("press 6 for reading a files")
#     print("press 7 for updating  a file")
#     print("press 8 for deleting a files")
#     print("press 0 to exit the application")


#     res=int(input("Tell your response:-"))

#     if res==1:
#         createfolder()
#     if res==2:
#         listingfoldersandfile()
#     if res==3:
#         updatingfolder()
#     if res==4:
#         deletefolder()

#     if res==5:
#         createfile()

#     if res==6:
#         readfile()

#     if res==7:
#         updatefile()

#     if res==8:
#         deletefile()
#     if res==8:
#         break



