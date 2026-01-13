def vocoloup():
    f=open('story.txt')
    data=f.read()
    vowel=0
    consonant=0
    uppercase=0
    lowercase=0
    
    for i in data:
        if i in "aeiouAEIOU":
            vowel=vowel+1
        else:
            consonant=consonant+1

            
        if i.isupper():
            uppercase=uppercase+1
        else:
            lowercase=lowercase+1
    print(lowercase)
    f.close()
def lencheck(l,m):
    f=open('story.txt')
    data=f.read()
    for i in data.split():
        c = 0
        if m==1:

            if len(i)>l:
                print(i)
                c+=1
            print(c)
        elif m==2:
            if len(i)<l:
                print(i)
            print(c)
    f.close()
def create(name,degree,delimiter):
    try:
        f=open(name+".txt")
        f=open(name+".txt","a")
        done = "n"
        while done == "n":
            for i in range(degree):
                a=input("Enter the value to input")
                f.write(a+delimiter)
            f.write("\n")
            done=input("Done?(y/n):")
        print("Table creation complete")
        f.close()
    except FileNotFoundError:
        f=open(name+".txt","w")
        done = "n"
        while done == "n":
            for i in range(degree):
                a=input("Enter the value to input")
                f.write(a+delimiter)
            f.write("\n")
            done=input("Done?(y/n):")
        print("Table creation complete")
        f.close()
def modify(tableName,sno,new):
    fin=open(tableName+".txt")
    fout=open(tableName+".txt","w")
    done="n"
    while done == "n":
        if sno in fin.read().split("\n"):
            pass