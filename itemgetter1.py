students=[('jane',22,'A'),('dave',32,'B'),('sally',17,'B')]
from operator import itemgetter
result=sorted(students,key=itemgetter(1))
print(result)
