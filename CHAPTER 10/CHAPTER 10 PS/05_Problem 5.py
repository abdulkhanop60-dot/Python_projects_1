import random
class Train:
    def __init__(self , Trainno):
        self.Trainno = Trainno
    def book(self , fro , to):
        print(f"Ticket is booked in train no : {self.Trainno} from {fro} to {to}")
    def getStatus(self):
        print(f"Train no : {self.Trainno} is running on time")
    def getFare(self, fro , to):
        print(f"Train fare of train no : {self.Trainno} from {fro} to {to} is {random.randint(555 , 5555)}") 
t = Train(14300)
t.book("Karachi" , "Lahore")
t.getStatus()
t.getFare("Karachi" , "Lahore")             



