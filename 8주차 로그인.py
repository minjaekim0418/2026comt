real_id = 'abc'
real_pw = '123'


#id 없을때 id 없다
#pw 없을때 pw 없다
#틀리면 id or pw 둘중 하나 틀리다
#성공하면 로그인 성공
#로그인 성공할때까지 반복

while True:
    my_id=input()
    my_pw=input()
    if my_id == '':
        print("ID를 입력하세요")
    elif my_pw == '':
        print("PW를 입력하세요.")
    elif my_id != real_id or my_pw != real_pw:
        print("ID 혹은 PW가 틀렸습니다.")
    elif my_id == real_id and my_pw == real_pw:
        print("로그인 성공!")
        break
    else:
        print("로그인 실패")
        