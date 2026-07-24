import random
import sys

QUIZ_BANK = [
    {"question": "현재 작업 중인 디렉터리의 위치(경로)를 출력하는 명령어는?", "answer": "pwd"},
    {"question": "디렉터리 내의 파일 및 폴더 목록을 출력하는 명령어는?", "answer": "ls"},
    {"question": "디렉터리를 이동할 때 사용하는 명령어는?", "answer": "cd"},
    {"question": "새로운 디렉터리(폴더)를 생성하는 명령어는?", "answer": "mkdir"},
    {"question": "파일이나 디렉터리를 삭제하는 명령어는?", "answer": "rm"},
    {"question": "파일의 내용을 화면에 출력(확인)하는 명령어는?", "answer": "cat"},
]