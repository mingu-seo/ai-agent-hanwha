role = "user" # 대입연산
content = "연차는 며칠이야?"

print(role)
print(content)
print(id(role))
print(id(content))

# 여기는 파이썬 기본자료형
model = "gpt-6-luna"      # str   문자열 string
max_tokens = 500           # int   정수 integer
temperature = 0.7          # float 실수
stream = False             # bool  참/거짓 boolean
reply = None               # None  값 없음

print(type(model))
print(type(max_tokens))
print(type(temperature))
print(type(stream))
print(type(reply))
print(type(print))
print(1111)

class Member:
    pass
m = Member()
print(type(m))

a = type(model)
print(a)

print(type(model))
model = 100 # 다른값으로 저장(변경)
print(type(model))

name = None

user_input = "15"

print(user_input + "1")       # 문자열 + 문자열 = 이어 붙이기
print(int(user_input) + 1)    # 정수 + 정수 = 덧셈
print(str(15) + "일")         # 정수를 문자열로
print(float("0.7"))           # 문자열을 실수로
b = ' '
print(type(b))
b = bool(b)                   # 문자열을 불리언으로
print(b)
print(type(b))

total_days = 38
print(total_days / 7)
print(total_days // 7, total_days % 7)   # 38일은 몇 주 며칠?
print(10 / 4, 10 // 4, 2 ** 10)

input_tokens = 1200     # 보낸 토큰
output_tokens = 350     # 받은 토큰
price_per_1k = 0.6      # 1,000 토큰당 가격 (가상)

cost = (input_tokens + output_tokens) / 1000 * price_per_1k
print(cost)
print(round(cost, 4))
print(0.1 + 0.2)  # 부동소수점 오차

role = "user"
years = 2
is_admin = False

print(years >= 1)
print(years == 1)
print(role == "user")
print(years >= 1 and not is_admin)
print(role == "user" or role == "assistant")

count = 0
count += 1      # count = count + 1 과 같다
count += 1
print(count)

# 기본
join_months = 8
leave_days = join_months * 1
print(leave_days)                         # 8

# 확장
meal = 30000
hotel = 100000
print(meal * 3 + hotel * 2)               # 290000

# 도전
cost = 10 * (800 / 1000 * 0.15 + 300 / 1000 * 0.6)
print(round(cost, 2))                     # 3.0

def test() :
    print("test() 함수가 호출되었습니다.")
    return True

print(1 > 1 or test())