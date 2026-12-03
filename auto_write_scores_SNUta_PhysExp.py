import keyboard
import time

# 파일에서 이름 읽기
def load_names(filename):
    with open(filename, "r", encoding="utf-8") as f:
        names = [line.strip() for line in f if line.strip()]
    return names

names = load_names("names.txt")

running = False

def run_macro():
    global running
    if running:
        print("이미 실행 중")
        return

    running = True

    print("start writing")
    time.sleep(0.5)
    names = load_names("names.txt")

    try:
        for name in names:
            keyboard.write(name)
            time.sleep(0.05)

            for _ in range(4):
                keyboard.send("tab")
                time.sleep(0.05)

        print("완료")
    finally:
        running = False


# 핫키 등록
keyboard.add_hotkey("ctrl+f8", run_macro)

print("Ctrl+F8 누르면 실행 / ESC 누르면 종료")
keyboard.wait("esc")