def Addfacility(BookingID,Capacity,Price):
    Myfacility=[BookingID,str(Capacity),str(Price)]
    MyAdd=Myfacility[0]+","+Myfacility[1]+","+Myfacility[2]
    Repeated=False
    try:
        File1=open("court.txt",'r')
        for line in File1:
            Line=line.strip().split(",")
            if Line[0].lower()==Myfacility[0].lower():
                print("Facility already exists!")
                Repeated=True
                break
        File1.close()
        if Repeated!=True:
            File1 = open("court.txt", 'a')
            File1.write(MyAdd+"\n")
            File1.close()
    except IOError:
        print("File Doesnt exists")

def AddMembership(ID,Membership,ExpiryDate):
    MyMembership=[ID,Membership,ExpiryDate]
    MyAdd=MyMembership[0]+","+MyMembership[1]+","+MyMembership[2]
    Repeated = False
    try:
        File1=open("membership.txt",'r')
        for line in File1:
            Line=line.strip().split(",")
            if Line[0].lower()==MyMembership[0].lower():
                Repeated = True
                print("Member already has a membership!")
                break
        File1.close()
        if Repeated!=True:
            File1=open("membership.txt",'a')
            File1.write(MyAdd + "\n")
            File1.close()
    except IOError:
        print("File Doesnt exists")

def ViewFacility():
    try:
        File1=open("court.txt",'r')
        for line in File1:
            print(line.strip())
        File1.close()
    except IOError:
        print("File Doesnt exists")

def ViewMembership():
    try:
        File1=open("membership.txt",'r')
        for line in File1:
            print(line.strip())
        File1.close()
    except IOError:
        print("File Doesnt exists")


def ViewBookings():
    try:
        File1=open("booking.txt",'r')
        for line in File1:
            print(line.strip())
        File1.close()
    except IOError:
        print("File Doesnt exists")


def ViewClassReg():
    try:
        File1=open("class_registration.txt",'r')
        for line in File1:
            print(line.strip())
        File1.close()
    except IOError:
        print("File Doesnt exists")

def SearchFacility(CourtID):
    count=0
    try:
        File1=open("court.txt",'r')
        for line in File1:
            Line=line.strip().split(",")
            count+=1
            if Line[0]==CourtID:
                print(CourtID," has been found at the line number ",count)
                break
        File1.close()
    except IOError:
        print("File Doesnt exists")

def SearchMembership(MemberID):
    count=0
    try:
        File1=open("membership.txt",'r')
        for line in File1:
            Line=line.strip().split(",")
            count+=1
            if Line[0]==MemberID:
                print(MemberID," has been found at the line number ",count)
                break
        File1.close()
    except IOError:
        print("File Doesnt exists")

def SearchBooking(BookingID):
    count=0
    try:
        File1=open("booking.txt",'r')
        for line in File1:
            Line=line.strip().split(",")
            count+=1
            if Line[0]==BookingID:
                print(BookingID," has been found at the line number ",count)
                break
        File1.close()
    except IOError:
        print("File Doesnt exists")

def SearchClassreg(ClassID):
    count=0
    try:
        File1=open("class_registration.txt",'r')
        for line in File1:
            Line=line.strip().split(",")
            count+=1
            if Line[0]==ClassID:
                print(ClassID," has been found at the line number ",count)
                break
        File1.close()
    except IOError:
        print("File Doesnt exists")\


def UpdateFacilities(CourtID,Capacity,Rate):
    MyFacility = [CourtID,str(Capacity),str(Rate)]
    Exists = False
    try:
        File1 = open("court.txt", 'r')
        File2 = open("temp.txt", "w")
        for line in File1:
            Line = line.strip().split(",")
            if Line[0] == MyFacility[0]:
                Exists = True
            else:
                File2.write(Line[0] + "," + Line[1] + "," + Line[2] + "\n")
        File1.close()
        File2.close()
        if Exists == False:
            print(CourtID, " doesnt exist as a facility.")
        else:
            File1 = open("court.txt", 'w')
            File2 = open("temp.txt", "r")
            File1.write(MyFacility[0] + "," + MyFacility[1] + "," + MyFacility[2] + "\n")
            for line in File2:
                Line = line.strip()
                File1.write(Line + "\n")
        File1.close()
        File2.close()
    except IOError:
        print("File Not Found")

def UpdateMembershiprecord(MemID,Membership,Expiry):
    MyMem=[MemID,Membership,str(Expiry)]
    Exists=False
    try:
        File1=open("membership.txt",'r')
        File2=open("temp.txt","w")
        for line in File1:
            Line=line.strip().split(",")
            if Line[0]==MyMem[0]:
                Exists=True
            else:
                File2.write(Line[0]+","+Line[1]+","+Line[2]+"\n")
        File1.close()
        File2.close()
        if Exists==False:
            print(MemID," doesnt have an active membership.")
        else:
            File1 = open("membership.txt", 'w')
            File2 = open("temp.txt", "r")
            File1.write(MyMem[0]+","+MyMem[1]+","+MyMem[2]+"\n")
            for line in File2:
                Line = line.strip()
                File1.write(Line+"\n")
        File1.close()
        File2.close()
    except IOError:
        print("File Not Found")












