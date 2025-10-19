import random
class Train:
    def __init__(slf,trainNo):
        slf.trainNo = trainNo

    def bookticket(slf,fro,to):
        print(f"Ticket is book in train no : {slf.trainNo} from {fro} to {to}")

    def getStatus(slf):
        print(f"Train no : {slf.trainNo} is running on time")

    def getFare(slf,trainNo,fro,to):
        print(f"Ticket fare in train no : {slf.trainNo} from {fro} to {to} is {random.randint(2000,9999)}")


t=Train(12344235)
t.bookticket("Jaipur","Shimla")
t.getStatus()
t.getFare(12344235,"Jaipur","Shimla")
