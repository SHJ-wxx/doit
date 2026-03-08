import time

def elapsed(original_func):
    def wrapper(*args,**kwargs):
        start=time.time()
        result=original_func(*args,**kwargs)
        end=time.time()
        print('경과한 시간은 %f입니다.' %(end-start))
        return result
    return wrapper

@elapsed
def myfunc(msg):
    print('"%s"를 출력합니다.' % msg)

myfunc('You need python')
