class Task:
    """Một việc học với thời lượng ước tính (phút)."""

    def __init__(self, title, minutes):
        self.title = title
        self.minutes = minutes
        self.done = False


class StudyPlan:
    """Danh sách việc học."""

    def __init__(self):
        self.tasks = []

    def add(self, task):
        self.tasks.append(task)

    def total_minutes(self):
        return sum(t.minutes for t in self.tasks)

    def remaining_minutes(self):
        return sum(t.minutes for t in self.tasks if not t.done)

    def mark_done(self, title):
        for t in self.tasks:
            if t.title == title:
                t.done = True
                return
        raise ValueError(f"không có việc: {title}")

    def __len__(self):
        return len(self.tasks)


if __name__ == "__main__":
    plan = StudyPlan()
    plan.add(Task("Xem lecture 20", 80))
    plan.add(Task("Làm finger exercise", 30))
    plan.add(Task("Viết bài tập tự soạn", 90))
    assert len(plan) == 3
    assert plan.total_minutes() == 200
    assert plan.remaining_minutes() == 200
    plan.mark_done("Làm finger exercise")
    assert plan.remaining_minutes() == 170
    assert plan.total_minutes() == 200
    try:
        plan.mark_done("Không tồn tại")
        raised = False
    except ValueError:
        raised = True
    assert raised
    print("OK")
