from random import randint

class Train:

    def __init__(self,TrainNo):
        self.trainNo=TrainNo

    def book(self,From, To):
        print(f"Ticket is book in tain No: {self.trainNo} from {From} to {To}")

    def getStatus(self):
        print(f"Train on {self.trainNo} running on time")

    def getFare(self,From,To):
        print(f"Ticket fair in tain No: {self.trainNo} from {From} to {To} is {randint(234,3243)}")

    
t=Train(12399)
t.book("Bhopal","Bihar")
t.getStatus()
t.getFare("Bhopal","Bihar")