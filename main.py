from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QRadioButton,
    QPushButton,
    QGroupBox,
    QVBoxLayout,
    QHBoxLayout,
    QButtonGroup
)

from random import shuffle, choice
import platform


class Question:
    def __init__(self, question, right_answer, wrong1, wrong2, wrong3):
        self.question = question
        self.right_answer = right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3


def ask(q: Question):
    shuffle(answers)

    lb_Question.setText(q.question)
    lb_Correct.setText(q.right_answer)

    answers[0].setText(q.right_answer)
    answers[1].setText(q.wrong1)
    answers[2].setText(q.wrong2)
    answers[3].setText(q.wrong3)


def check_answer():
    if answers[0].isChecked():
        main_win.correct += 1
        show_correct("CORRECT!!!")
    else:
        main_win.incorrect += 1
        show_correct("NO!!! INCORRECT!!!")

    print("Статистика:")
    print("Всього було задано запитань:", main_win.total)
    print("Правильних відповідей:", main_win.correct)
    print("Помилок:", main_win.incorrect)
    print(
        "Рейтинг (% правильних):",
        (main_win.correct / main_win.total) * 100,
        "%"
    )


def show_correct(res):
    lb_Result.setText(res)
    show_result()


def show_result():
    RadioGroupBox.hide()
    AnsGroupBox.show()
    btn_OK.setText("Наступне питання")


def show_question():
    RadioGroupBox.show()
    AnsGroupBox.hide()

    RadioGroup.setExclusive(False)

    rbtn_1.setChecked(False)
    rbtn_2.setChecked(False)
    rbtn_3.setChecked(False)
    rbtn_4.setChecked(False)

    RadioGroup.setExclusive(True)

    btn_OK.setText("Відповідь")


def test_start():
    if btn_OK.text() == "Відповідь":
        check_answer()
    else:
        next_question2()
        show_question()


def next_question():
    main_win.total += 1
    question = choice(question_list)
    ask(question)


def next_question2():
    main_win.total += 1
    main_win.pointer += 1

    pointer = main_win.pointer

    if pointer > len(question_list) - 1:
        main_win.pointer = 0
        pointer = 0

    question = question_list[pointer]
    ask(question)


app = QApplication([])

main_win = QWidget()
main_win.resize(300, 200)
main_win.setWindowTitle("MEMORY cards")

main_win.pointer = -1
main_win.total = 0
main_win.correct = 0
main_win.incorrect = 0


# Питання

lb_Question = QLabel("Тут буде питання?")


# Варіанти відповідей

RadioGroupBox = QGroupBox("Варіанти відповідей")

rbtn_1 = QRadioButton("Відповідь 1")
rbtn_2 = QRadioButton("Відповідь 2")
rbtn_3 = QRadioButton("Відповідь 3")
rbtn_4 = QRadioButton("Відповідь 4")

answers = [rbtn_1, rbtn_2, rbtn_3, rbtn_4]

RadioGroup = QButtonGroup()

RadioGroup.addButton(rbtn_1)
RadioGroup.addButton(rbtn_2)
RadioGroup.addButton(rbtn_3)
RadioGroup.addButton(rbtn_4)


# Розташування відповідей

layout_ans1 = QHBoxLayout()
layout_ans2 = QVBoxLayout()
layout_ans3 = QVBoxLayout()

layout_ans2.addWidget(rbtn_1)
layout_ans2.addWidget(rbtn_2)

layout_ans3.addWidget(rbtn_3)
layout_ans3.addWidget(rbtn_4)

layout_ans1.addLayout(layout_ans2)
layout_ans1.addLayout(layout_ans3)

RadioGroupBox.setLayout(layout_ans1)


# Результати

AnsGroupBox = QGroupBox("Результат")

lb_Result = QLabel("Правильно чи ні?")
lb_Correct = QLabel("Правильна відповідь")

layout_res = QVBoxLayout()

layout_res.addWidget(
    lb_Result,
    alignment=(Qt.AlignLeft | Qt.AlignTop)
)

layout_res.addWidget(
    lb_Correct,
    alignment=Qt.AlignCenter
)

AnsGroupBox.setLayout(layout_res)


# Кнопка

btn_OK = QPushButton("Відповідь")


# Головне розташування

layout_line1 = QHBoxLayout()
layout_line2 = QHBoxLayout()
layout_line3 = QHBoxLayout()

layout_line1.addWidget(
    lb_Question,
    alignment=Qt.AlignCenter
)

layout_line2.addWidget(RadioGroupBox)
layout_line2.addWidget(AnsGroupBox)

layout_line3.addStretch(1)
layout_line3.addWidget(btn_OK, stretch=4)
layout_line3.addStretch(1)

layout_main = QVBoxLayout()

layout_main.addLayout(layout_line1)
layout_main.addLayout(layout_line2)
layout_main.addLayout(layout_line3)

layout_main.setSpacing(20)

btn_OK.clicked.connect(test_start)

AnsGroupBox.hide()


# Список запитань

question_list = []

question_list.append(Question(
    "Який клас у TF2 лікує союзників?",
    "Medic",
    "Spy",
    "Heavy",
    "Scout"
))

question_list.append(Question(
    "Який клас може ставати невидимим?",
    "Spy",
    "Engineer",
    "Soldier",
    "Demoman"
))

question_list.append(Question(
    "Який клас будує турелі?",
    "Engineer",
    "Pyro",
    "Sniper",
    "Medic"
))

question_list.append(Question(
    "Яка команда має синій колір?",
    "BLU",
    "RED",
    "GRN",
    "YLW"
))

question_list.append(Question(
    "Яку основну зброю використовує Heavy?",
    "Мініган",
    "Лук",
    "Дробовик",
    "Револьвер"
))

question_list.append(Question(
    "Який клас використовує вогнемет?",
    "Pyro",
    "Scout",
    "Sniper",
    "Medic"
))

question_list.append(Question(
    "Скільки класів є в TF2?",
    "9",
    "8",
    "10",
    "12"
))

question_list.append(Question(
    "Який клас найшвидше бігає?",
    "Scout",
    "Heavy",
    "Engineer",
    "Medic"
))

question_list.append(Question(
    "Який клас використовує снайперську гвинтівку?",
    "Sniper",
    "Spy",
    "Soldier",
    "Pyro"
))

question_list.append(Question(
    "Який клас має ракетницю?",
    "Soldier",
    "Scout",
    "Medic",
    "Spy"
))

question_list.append(Question(
    "Який клас використовує липкі бомби?",
    "Demoman",
    "Heavy",
    "Engineer",
    "Sniper"
))

question_list.append(Question(
    "Який режим гри пов'язаний із вагонеткою?",
    "Payload",
    "Arena",
    "Mannpower",
    "Pass Time"
))

question_list.append(Question(
    "Хто може маскуватися під інших гравців?",
    "Spy",
    "Engineer",
    "Pyro",
    "Heavy"
))

question_list.append(Question(
    "Яка компанія створила TF2?",
    "Valve",
    "Mojang",
    "Epic Games",
    "Ubisoft"
))

question_list.append(Question(
    "Який клас має найбільше здоров'я?",
    "Heavy",
    "Scout",
    "Spy",
    "Engineer"
))


# Запуск запитань

next_question2()


# Інформація про пристрій

print("Інформація про пристрій:")
print("Операційна система:", platform.system())
print("Версія ОС:", platform.version())
print("Архітектура ОС:", platform.architecture()[0])
print("Ім'я пристрою:", platform.node())
print("Версія Python:", platform.python_version())


main_win.setLayout(layout_main)
main_win.show()

app.exec_()
