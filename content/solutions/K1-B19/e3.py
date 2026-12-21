class Question:
    """Câu hỏi chung; subclass định nghĩa check(answer)."""

    def __init__(self, prompt, points):
        self.prompt = prompt
        self.points = points

    def check(self, answer):
        raise NotImplementedError


class MultipleChoice(Question):
    def __init__(self, prompt, choices, correct_index, points=1):
        super().__init__(prompt, points)
        self.choices = choices
        self.correct_index = correct_index

    def check(self, answer):
        return answer == self.correct_index


class TrueFalse(Question):
    def __init__(self, prompt, correct, points=1):
        super().__init__(prompt, points)
        self.correct = correct

    def check(self, answer):
        return answer is self.correct


class ShortAnswer(Question):
    def __init__(self, prompt, accepted, points=1):
        super().__init__(prompt, points)
        self.accepted = [a.strip().lower() for a in accepted]

    def check(self, answer):
        return answer.strip().lower() in self.accepted


def grade(questions, answers):
    """Tổng điểm của các câu trả lời đúng; answers[i] là câu trả lời cho questions[i]."""
    total = 0
    for i in range(len(questions)):
        if questions[i].check(answers[i]):
            total += questions[i].points
    return total


if __name__ == "__main__":
    quiz = [
        MultipleChoice("7 // 2 bằng?", ["3.5", "3", "4"], 1, points=2),
        TrueFalse("List là immutable.", False),
        ShortAnswer("Từ khoá định nghĩa hàm?", ["def"], points=2),
    ]
    assert grade(quiz, [1, False, "  DEF "]) == 5
    assert grade(quiz, [0, False, "def"]) == 3
    assert grade(quiz, [2, True, "function"]) == 0
    print("OK")
