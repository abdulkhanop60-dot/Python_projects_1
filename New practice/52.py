import random
class Train:
    def __init__(self , trainno):
        self.trainno = trainno
       
    def book(self , to , fro):
        print(f"You Booked train with trainno : {self.trainno} form {fro} to {to}")
    def getstatus(self , to , fro):
        print(f"The Trainno : {self.trainno} from {fro} to {to} is raedy to Go!!")
    def Fare(self):
        print(f"The Fare of trainno : {self.trainno} is {random.randint(555 , 5000)}")
a = Train(221122)
a.getstatus("Lahore" , "Isl")                    