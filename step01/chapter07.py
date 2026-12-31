Message = dict[str, str]
Conversation = list[Message]

# 함수 정의
def greet():
    print("안녕하세요. 사내 규정 도우미입니다.")


# 함수 호출(실행)
greet()
greet()

def make_message(role, content):
    return {"role": role, "content": content}

msg = make_message("user", "연차는 며칠이야?")
print(msg)


v = round(3.141592, 2)
print(v)


def test() :
    print('1')
    return
    print('2')
    print('3')

test()
print('test()밑에')

def add_message(conversation, role, content):
    conversation.append(make_message(role, content))

conversation = []
add_message(conversation, "system", "너는 사내 규정 도우미다.")
add_message(conversation, "user", "연차는 며칠이야?")
add_message(conversation, "assistant", "입사 1년 이상이면 연 15일이다.")
add_message(conversation, "user", "출장비 한도는?")

print((conversation))

number = 1
def add_number(number, value):
    number += value

add_number(number, 1)
add_number(number, 1)
add_number(number, 1)
add_number(number, 1)
print(number)

def last_messages(conversation, n=2):
    return conversation[-n:]

print(len(last_messages(conversation)))       # n을 안 주면 2
print(len(last_messages(conversation, 3)))    # 위치로 전달
print(last_messages(conversation, n=1))       # 이름으로 전달


print('user', 'USER', 'xxx', end=' ')
print('user', 'USER', end=' ')
print('user', 'USER', end=' ')


# 숫자를 입력받아서 합계를 리턴하는 함수
def total(*args):
    print(type(args))
    t = 0
    for n in args:
        t += n
    return t


result = total(1,2,3,4,5,6,7)
print(result)

def total2(**kwargs):
    print(type(kwargs))

total2(name='홍길동', age=20, address='서울시 강남구')

def format_history(conversation, show_system=False):
    lines = []
    for m in conversation:
        if m["role"] == "system" and not show_system:
            continue
        lines.append(f"[{m['role']}] {m['content']}")
    return "\n".join(lines)

print(format_history(conversation))
print("---")
print(format_history(conversation, show_system=True))

def count_by_role(conversation):
    user_count = 0
    assistant_count = 0
    for m in conversation:
        if m["role"] == "user":
            user_count += 1
        elif m["role"] == "assistant":
            assistant_count += 1
    return user_count, assistant_count

users, assistants = count_by_role(conversation)
print(users, assistants)

a = (1,2,3,4,5)
# print(type(a))

def contains_banned(text, banned=("비밀번호", "주민번호", "계좌")):
    """금칙어가 하나라도 있으면 True를 돌려준다."""
    return any(word in text for word in banned)

print(contains_banned("비밀번호 바꾸는 법"))
print(contains_banned("연차 신청 방법"))
print(contains_banned("메신저 전송", banned=["메신저"]))

# 전역변수 global
total = 0

def add_cost(cost):
    # 지역변수 local variable
    total = cost        # 함수 안에서 새로 만든 변수
    name='홍길동'
    return total

add_cost(5)
print(total)
# print(name)

total = 0

def add_cost2(cost):
    global total
    total = cost

add_cost2(5)
print(total)

def start_message(role, content, conversation=[]):
    conversation.append({"role": role, "content": content})
    return conversation

a = start_message("user", "첫 대화")
b = start_message("user", "새 대화")
print(b)


a = [1]
def test(a):
    a[0] += 1

test(a)
print(a)