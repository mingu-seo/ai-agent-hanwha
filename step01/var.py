a = '1'
b = a
b = '1'
print(a)
print(id(a),id(b))

a = [1,2,3]
b = a # 주소값 저장
b[0] = 4
print(a)
print(id(a),id(b))


class Member:
    def __init__(self, name):
        self.name = name
    def __eq__(self, other):
        return self.name == other.name

# m1 = Member()
# m1.name = '홍길동'

# m2 = m1 # 주소값 대입

# m2.name = '김철수'
# print(m1.name)
# print(id(m1),id(m2))

# a = [1,2,3]
# b = [1,2,3]
# print(id(a), id(b))
# print(a == b) # 값 비교

# a = 1
# b = 1
# print(a == b)

m1 = Member("홍길동")
m2 = Member("김길동")
print(m1 == m2) # 값 비교
print(type(m1))
