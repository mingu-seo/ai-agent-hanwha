questions = ["연차는 며칠이야?", "출장비 한도는?", "비밀번호 변경 주기는?"]

print(questions)
print(len(questions))
print(questions[0])
print(questions[-1])

print(questions[1:3])
# print(questions[3])

questions.append("교육비 지원되나?")    # 맨 뒤에 추가
print(questions)
print(questions[-2:])                     # 마지막 2개
print("출장비 한도는?" in questions)      # 들어 있는가

last = questions.pop()                    # 맨 뒤 것을 꺼내며 삭제
print(last)
print(questions)

print("출장비" in questions)      # 들어 있는가

a = [1,'2',3.14,True,[1,2,3],{"key":"value"}]

message = {"role": "user", "content": "연차는 며칠이야?"}

print(message)
print(message["role"])
print(message["content"])

message["content"] = "연차 신청은 언제까지 해야 해?"   # 있는 키 → 바꾼다
message["time"] = "09:30"                               # 없는 키 → 추가한다
print(message)
print(type(message))

print(message.get("model"))
print(message.get("model", "알 수 없음"))

print(list(message.items())[0])
conversation = [
    {"role": "system", "content": "너는 사내 규정 도우미다."},
    {"role": "user", "content": "연차는 며칠이야?"},
    {"role": "assistant", "content": "입사 1년 이상이면 연 15일이다."},
]
conversation.append({"role": "user", "content": "신청은 언제까지 해?"})

print(len(conversation))
print(conversation[-1])
print(conversation[-1]["content"])
print(conversation[1]["role"])
print(conversation[-1]["content"])


c = conversation[-1]
c2 = c['content']
print(c2)

pair = ("user", "연차는 며칠이야?")
role, content = pair          # 언패킹: 한 번에 나눠 담기

print(role)
print(content)

# role = pair[0]
# content = pair[1]

# pair[0] = "assistant"    # 튜플은 수정 불가
print(type(pair))
t = (1,)
print(type(t))

a = (1 * (2**2)) + 3

allowed_roles = {"system", "user", "assistant"}
print("user" in allowed_roles)
print("admin" in allowed_roles)

tags = ["연차", "출장", "연차", "보안", "연차"]
print(set(tags))
print(len(set(tags)))


numbers = [1,2,3]
numbers.append([4,5,6])
print(numbers)
numbers.extend([7,8,9])
numbers = numbers + [10,11,12]
print(numbers)

print(numbers[3][1])

matrix = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
print(matrix[0][1])