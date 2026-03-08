with open('euc_kr.txt', encoding='euc-kr') as f:
    data=f.read()

data=data+'\n'+'추가 문자열'

with open('euc_kr.txt', encoding='euc-kr',mode='w') as f:
    f.write(data)
