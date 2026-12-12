# BookingID/CourtID/EmployeeID/MemberID/BookingDate/StartTime/EndTime

def addbooking(Cid,empid,mebid,date,stime,etime):
    class1=[Cid,empid,mebid,date,str(stime),str(etime)]
    found=False
    count=0
    try:
        file=open("booking.txt","r")
        for line in file:
            count+=1
            line=line.strip().split(",")
            if line[1]==Cid and line[4]==date and line[5]==stime and line[6]==etime:
                print("time slot booked")
                found=True
        file.close()
        Zeros=""
        if count>=1000:
            Zeros=Zeros
        elif count>=100:
            Zeros="0"
        elif count>=10:
            Zeros="00"
        else:
            Zeros="000"
        count+=1
        Booking="BK"+Zeros+str(count)
        myclass = Booking+","+class1[0] + "," + class1[1] + "," + class1[2] + "," + class1[3] + "," + class1[4] + "," + class1[5]
        if found==False:
            File1 = open("booking.txt",'a')
            File1.write(myclass+"\n")
            File1.close()
    except IOError:
        print("file could not open")


addbooking("FBA09","EMP001","MEM001","2026-12-25","0900","1000")


