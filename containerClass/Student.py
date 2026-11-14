
class Student:
    def __init__(self, fName="", lName="",  email="", age=0, ssn=-1):
        self.fName = fName 
        self.lName = lName
        self.email = email
        self.age = int(age)
        self.ssn = int(ssn.replace("-", ""))

    def __eq__(self, rhs):
        if not isinstance(rhs, Student):
            return False
        return self.ssn == rhs.ssn

    def __hash__(self):
        return hash(self.ssn)

    def getSsn(self):
        return self.ssn

    def __gt__(self,rhs):
        return self.ssn > rhs.ssn

    def __ge__(self,rhs):
        return self.ssn >= rhs.ssn

    def __lt__(self,rhs):
        return self.ssn < rhs.ssn

    def __le__(self,rhs):
        return self.ssn <= rhs.ssn

    #insert
    #traverse and print ars age
