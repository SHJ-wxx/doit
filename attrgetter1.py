from operator import attrgetter
class Students:
    def __init__(self,name,age,grade):
        self.name=name
        self.age=age
        self.grade=grade

students=[Students('jane',22,'A'),Students('dave',32,'B'),Students('sally',17,'B'),]
result=sorted(students,key=attrgetter('age'))
