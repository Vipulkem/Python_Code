import random
class Train:
    def __init__(self,trainNo):
        self.trainNo = trainNo

    def bookticket(self,fro,to):
        print(f"Ticket is book in train no : {self.trainNo} from {fro} to {to}")

    def getStatus(self):
        print(f"Train no : {self.trainNo} is running on time")

    def getFare(self,trainNo,fro,to):
        print(f"Ticket fare in train no : {self.trainNo} from {fro} to {to} is {random.randint(2000,9999)}")


t=Train(12344235)
t.bookticket("Jaipur","Shimla")
t.getStatus()
t.getFare(12344235,"Jaipur","Shimla")
