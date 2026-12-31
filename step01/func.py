def calculate(func, a,b):
    return func(a,b) # 실행

def add(a,b):
    return a+b
def sub(a,b):
    return a-b

calculate(add, 1,2) # add함수를 전달
calculate(sub, 1,2) # sub함수를 전달

# lambda 함수(익명함수, 일회용)
calculate(lambda a,b: a+b, 1,2) # add함수를 전달


def greet(name):
    text = f"안녕하세요. {name}님"
    return lambda: text # 람다함수로 text를 돌려줌

g1 = greet("홍길동")
print(g1()) # 람다함수 실행
g2 = greet("김철수")
print(g2()) # 람다함수 실행

def getEmployee(id):
    """해당 id의 사원정보를 돌려주는 함수"""
    pass


def 용돈이체(용돈):
    def 이체():
        print(f"엄마가 {용돈}원을 이체해 주셨습니다.")
    return 이체

LLM이호출 = 용돈이체(10000) # 이체함수를 돌려줌
LLM이호출() # 이체함수 실행


print(len)

def add(a:int,b:int)->int:
    return a+b

print(add('1','2'))