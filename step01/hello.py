# step01/hello.py
print("안녕하세요. 사내 규정 도우미입니다.")
print("무엇을 도와드릴까요?")
print('안녕?')

# 변수
message = "1,000,000"

print(int(message.replace(",", "")))  # 문자열에서 쉼표 제거 후 정수로 변환
print(message[0:5])