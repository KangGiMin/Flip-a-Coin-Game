from tkinter import *
import random

# 1. 메인 윈도우 창 설정
window = Tk()
window.title("동전 던지기 게임")
window.geometry("600x700") 

try:
    # 파일 이름만 적어주기
    front_image = PhotoImage(file="동전 앞면.gif")
    back_image = PhotoImage(file="동전 뒷면.gif")
        
except Exception:
    #  이미지 로드 실패 시 try 안의 이름과 똑같이 맞춰 빈 이미지 객체 생성
    front_image = PhotoImage()
    back_image = PhotoImage()

# 2. 동전 던지기 핵심 로직 함수
def flip_coin():
    result = random.choice(["앞면", "뒷면"])
    
    result_label.config(text=f"결과: {result}입니다!", fg="blue" if result == "앞면" else "red")
    
    if result == "앞면":
        coin_label.config(image=front_image)
    else:
        coin_label.config(image=back_image)

# 3. 화면 UI 컴포넌트 배치
title_label = Label(window, text="동전 던지기 게임", font=("맑은 고딕", 20, "bold"))
title_label.pack(pady=10)

# 동전 이미지를 얹을 도화지(coin_label)를 추가
coin_label = Label(window)
coin_label.pack(pady=10)

result_label = Label(window, text="버튼을 눌러 동전을 던지세요!", font=("맑은 고딕", 14))
result_label.pack(pady=10)

flip_button = Button(window, text="동전 던지기!", font=("맑은 고딕", 12), bg="gold", fg="black", command=flip_coin)
flip_button.pack(pady=10)

window.mainloop()