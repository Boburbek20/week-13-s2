from abc import ABC, abstractmethod

class Course(ABC):
    def __init__(self, student):
        self.student = student
    @abstractmethod
    def price(self):
        pass

class Beginner(Course):
    def price(self):
        return 100_000

class Intermediate(Course):
    def price(self):
        return 250_000

class Advanced(Course):
    def price(self):
        return 500_000

class Report(ABC):
    @abstractmethod
    def generate(self, enrollments):
        pass

class TextReport(Report):
    def generate(self, enrollments):
        for course in enrollments:
            print(
                f"Student: {course.student} | Tuition: {course.price()}"
            )

class Mailer(ABC):
    @abstractmethod
    def send(self, enrollments):
        pass

class EmailMailer(Mailer):
    def send(self, enrollments):
        for course in enrollments:
            print(
                f"[EMAIL → {course.student}] "
                f"Enrolled. Pay {course.price()} £"
            )

class CoursePlatform:
    def __init__(self):
        self.enrollments = []
    def enroll(self, course: Course):
        self.enrollments.append(course)
    def run(self, report: Report, mailer: Mailer):
        report.generate(self.enrollments)
        mailer.send(self.enrollments)

platform = CoursePlatform()
platform.enroll(Beginner("Neo"))
platform.enroll(Intermediate("Trinity"))
platform.enroll(Advanced("Morpheus"))
platform.run(TextReport(), EmailMailer())