class Student:
    """Sinh viên với điểm theo từng môn."""

    def __init__(self, name):
        self.name = name
        self.scores = {}

    def add_score(self, course, score):
        self.scores[course] = score

    def average(self):
        if len(self.scores) == 0:
            raise ValueError("chưa có điểm")
        return sum(self.scores.values()) / len(self.scores)

    def best_course(self):
        best = None
        for course, score in self.scores.items():
            if best is None or score > self.scores[best]:
                best = course
        return best


if __name__ == "__main__":
    s = Student("Phúc")
    try:
        s.average()
        raised = False
    except ValueError:
        raised = True
    assert raised
    s.add_score("Giải tích 1", 7.5)
    s.add_score("Đại số tuyến tính", 8.0)
    s.add_score("Vật lý 1", 6.5)
    assert abs(s.average() - 22 / 3) < 1e-9
    assert s.best_course() == "Đại số tuyến tính"
    s.add_score("Vật lý 1", 9.0)
    assert s.best_course() == "Vật lý 1"
    other = Student("An")
    assert other.scores == {}
    print("OK")
