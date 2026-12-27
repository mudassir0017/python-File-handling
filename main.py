from pathlib import Path
import os


def creatfile():
    try:    
        name=input("enter your file name")
        path=Path(name)
        if not path.exists():
            with open(path,"w") as f:
                data=input("enter somthing inside your file")
                f.write(data)
            print("your file is created sucessfully")
        else:
            print("file is exists")
    except Exception as err:
        print(f"error occured as {err}")


def readfile():
    try:
        name=input("enter the file name")
        path=Path(name)
        if path.exists:
            with open(path,"r") as f:
                content=f.read()
                print(f"your file is here \n{content}")
    except Exception as err:
        print(f"error occured as {err}")

def updatefile():
    try:
        name=input("enter the file name")
        path=Path(name)
        if path.exists():
            print("1:rename the file")
            print("2: appending the content")
            print("3: overiting the file")
            choice=int(input("enter the choice"))
            if choice==1:
                newname=input("enter your new file name")
                newpath=Path(newname)
                if not newpath.exists():
                    path.rename(newpath)
                    print("rename is sucessfully")
                else:
                    print("file already exists")
            elif choice==2:
                with open(path,"a") as f:
                    data=input("enter the content")
                    f.write("\n"+data)
                    print("sucessfully apend")
            elif choice==3:
                with open(path,"w") as f:
                    data=input("enter content to overriting")
                    f.write(data)
                    print ("overite sucessfully")
    except Exception as err:
        print(f"error occured as {err}")                
def deletefile():
    try:
        name=input("enter the file name")
        path=Path(name)
        if path.exists():
            path.unlink()
            print("file is deleted sucessfully")
    except Exception as err:
        print(f"erro occured as {err}")
print("press 1 for creating flie")
print("press 2 for reading file")
print("press 3 for updating flie")
print("press 4 for deleting flie")

a= int(input(" enter your choise number:-"))
if a==1:
    creatfile()
if a==2:
    readfile()
if a==3:
    updatefile()
if a==4:
    deletefile()
