import sys

def run_loop(target_function):
    while True:
        target_function()

        while True:
            retry = input("\n게임을 다시 하시겠습니까? (y/N) ").strip().lower()

            if retry in ["y", "yes", "예"]:
                print("\n 게임을 다시 시작합니다!")
                break

            elif retry in ["n", "N", "no", "아니오", ""]:
                print("\n게임을 종료합니다. 수고하셨습니다~!")
                sys.exit(0)
            else:
                print("y 또는 N(Enter)를 입력해주세요.")