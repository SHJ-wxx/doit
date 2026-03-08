import zipfile
with zipfile.ZipFile('mytest.txt','w') as myzip:
    myzip.write('a.txt')
    myzip.write('b.txt')
    myzip.write('c.txt')
with zipfile.ZipFile('mytest.txt') as myzip:
    zipfile.extractall()
