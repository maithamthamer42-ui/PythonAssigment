# ClassID/CurrentAmount/MaxCapacity/SessionStart/SessionEnd/ClassDate/MinDOB
def AddClass(ClassID,EmpID,CA,MC,SS,SE,CD,MDOB):
    class1=[ClassID,EmpID,str(CA),str(MC),str(SS),str(SE),str(CD),str(MDOB)]
    myclass=class1[0]+ "," + class1[1]+ "," +class1[2]+ "," +class1[3]+ "," +class1[4]+ "," +class1[5]+ "," +class1[6]+ "," + class1[7]
    print(myclass)
    found=False
    try:
        file=open("class.txt","r")
        for line in file:
            line=line.strip().split(",")
            if line[0]==class1[0] and line[3]==class1[3] and line[5]== class1[5]:
                print("class already exists")
                found=True
                break
        file.close()
        if found==False:
            File1 = open("class.txt",'a')
            File1.write(myclass)
            File1.close()
    except IOError:
        print('CANNOT OPEN FILE')

# ClassID/MemberID/Attendance
def RegMember(ClassID,mID,Att):
    mem1=[ClassID,mID,Att]
    mymem=mem1[0]+ "," + mem1[1]+ "," + mem1[2]
    found = False
    try:
        file = open("class_registration.txt", "r")
        for line in file:
            line = line.strip().split(",")
            if line[0] == mem1[0]:
                print("member already registered")
                found = True
                break
        file.close()
        if found == False:
            File1 = open("class_registration.txt", 'a')
            File1.write(mymem+"\n")
            File1.close()
    except IOError:
        print('CANNOT OPEN FILE')

def RecordAttendance(MemID,ClassID):
    mem1 = [MemID,ClassID]
    mymem = mem1[0] + "," + mem1[1]
    Exists=False
    try:
        File1= open("class_registration.txt", "r")
        File2=open("temp.txt",'w')
        for line in File1:
            Line = line.strip().split(",")
            if Line[0] == mem1[0] and Line[1] == mem1[1]:
                TempVariable=Line
                Exists=True
            else:
                File2.write(line)
        File1.close()
        File2.close()
        if Exists==True:
            File1=open("class_registration.txt", "w")
            File2 = open("temp.txt", 'r')
            for line in File2:
                File1.write(line)
            File1.write(TempVariable[0]+","+TempVariable[1]+","+"Yes")
        else:
            print(MemID," Doesnt Attend ",ClassID," Session.")
    except IOError:
        print('CANNOT OPEN FILE')

def ViewClass():
    try:
        File1=open("class.txt",'r')
        for line in File1:
            print(line.strip())
        File1.close()
    except IOError:
        print("File Doesnt exists")

def ViewParticipationRecords():
    try:
        File1=open("class_registration.txt",'r')
        for line in File1:
            print(line.strip())
        File1.close()
    except IOError:
        print("File Doesnt exists")











