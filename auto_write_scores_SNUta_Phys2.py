from pathlib import Path
import time

import pyautogui


def main():
	scores_file = Path(__file__).with_name("scores.txt")
	if not scores_file.is_file():
		print(f"파일을 찾을 수 없습니다: {scores_file}")
		return

	scores = [line.strip() for line in scores_file.read_text(encoding="utf-8").splitlines()]
	scores = [score for score in scores if score]
	if not scores:
		print("scores.txt에 입력할 성적이 없습니다.")
		return

	print("입력할 창을 선택하세요. 5초 후 성적 입력을 시작합니다. 중단하려면 마우스를 화면 왼쪽 위로 옮기세요.")
	time.sleep(5)

	for score in scores:
		pyautogui.write(score, interval=0.03)
		pyautogui.press("enter")
		time.sleep(0.2)


if __name__ == "__main__":
	main()
