# [내가 정한 규칙]
# 100점에서 시작해서 잘못한 만큼 깎는다.
# 1. 늦게 내면 깎는다. 조금 늦은 사람과 많이 늦은 사람은 다르게 평가
# 2. 주석(본인 생각)이 없으면 깎는다.
# 3. 감점은 최대 10점까지만


# 점수를 A ~ F로 바꾸는 함수
def grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


# 과제를 평가하는 함수
def sumbit_assignment(on_time, late_min, has_comment, penalty):
    score = 100

    # 규칙 1 : 지각 감점
    if on_time == False:
        if late_min <= 30:          # 30분까지
            score = score - 10
        elif late_min <= 60:        # 1시간까지
            score = score - 20
        else:                       # 1시간 넘게
            score = score - 40

    # 규칙 2 : 주석이 없으면 감점
    if has_comment == False:
        score = score - 20

    # 규칙 3 : 감점은 10점을 넘을 수 없다
    if penalty > 10:
        penalty = 10
    score = score - penalty

    return grade(score)


# 결과 테스트
print(sumbit_assignment(True, 0, True, 8))      # 제출 True, 지각 제출 0분, 주석 여부 True, 감점 8
print(sumbit_assignment(False, 20, True, 5))    # 제출 False, 지각 제출 20분, 주석 여부 True, 감점 5
print(sumbit_assignment(True, 0, False, 5))     # 제출 True, 지각 제출 0분, 주석 여부 False, 감점 5
print(sumbit_assignment(False, 50, True, 15))   # 제출 False, 지각 제출 50분, 주석 여부 True, 감점 15
print(sumbit_assignment(False, 20, False, 8))   # 제출 False, 지각 제출 20분, 주석 여부 False, 감점 8
print(sumbit_assignment(False, 90, False, 0))   # 제출 False, 지각 제출 90분, 주석 여부 False, 감점 0