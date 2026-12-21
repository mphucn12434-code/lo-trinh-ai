class Task:
    def __init__(self, title, minutes):
        self.title = title
        self.minutes = minutes
        self.done = False


class StudyPlan:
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


class ReadingTask(Task):
    """Việc đọc: thời lượng suy ra từ số trang và tốc độ đọc."""

    def __init__(self, title, pages, pages_per_hour):
        super().__init__(title, pages / pages_per_hour * 60)
        self.pages = pages


class VideoTask(Task):
    """Việc xem video: thời lượng suy ra từ độ dài và tốc độ phát."""

    def __init__(self, title, video_minutes, speed):
        super().__init__(title, video_minutes / speed)
        self.speed = speed


if __name__ == "__main__":
    plan = StudyPlan()
    plan.add(Task("Ôn bài cũ", 30))
    plan.add(ReadingTask("Đọc lecture notes", 30, 20))
    plan.add(VideoTask("Xem lecture", 90, 1.5))
    assert plan.total_minutes() == 180
    plan.mark_done("Xem lecture")
    assert plan.remaining_minutes() == 120
    assert isinstance(plan.tasks[1], Task)
    print("OK")
