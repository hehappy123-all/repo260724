import random
import sys

QUIZ_BANK = [
    {"question": "현재 작업 중인 디렉터리의 위치(경로)를 출력하는 명령어는?", "answer": "pwd"},
    {"question": "디렉터리 내의 파일 및 폴더 목록을 출력하는 명령어는?", "answer": "ls"},
    {"question": "디렉터리를 이동할 때 사용하는 명령어는?", "answer": "cd"},
    {"question": "새로운 디렉터리(폴더)를 생성하는 명령어는?", "answer": "mkdir"},
    {"question": "파일이나 디렉터리를 삭제하는 명령어는?", "answer": "rm"},
    {"question": "파일의 내용을 화면에 출력(확인)하는 명령어는?", "answer": "cat"},
    {"question": "파일이나 디렉터리를 이동하거나 이름을 변경하는 명령어는?", "answer": "mv"},
]

def get_grade(score: int) -> str:
    if score == 3:
        return "A"
    elif score == 2:
        return "B"
    elif score == 1:
        return "C"
    else:
        return "F"

def run_quiz():
    print("\n==========================================")
    print("리눅스 명령어 퀴즈 게임을 시작합니다!")
    print("==========================================")

    selected_quizzes = random.sample(QUIZ_BANK, 3)
    correct_count = 0

    for idx, quiz in enumerate(selected_quizzes, 1):
        print(f"\n[문제 {idx}] {quiz['question']}")
        user_answer = input("정답 입력 : ").strip().lower()

        if user_answer == quiz['answer'].lower():
            print("정답입니다!")
            correct_count += 1
        else:
            print(f"틀렸습니다! 정답은 [{quiz['answer']}] 입니다.")

    grade = get_grade(correct_count)
    print("\n------------------------------------------")
    print(f"🎯 게임 종료! 총 3문제 중 {correct_count}문제를 맞추셨습니다.")
    print(f"🏅 당신의 최종 등급은 [{grade}] 입니다.")
    print("------------------------------------------")

from game.loop import run_loop

if __name__ == "__main__":
    run_loop(run_quiz)