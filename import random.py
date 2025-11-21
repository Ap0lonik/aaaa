import random


class Student:
def __init__(self, name):
self.name = name
self.energy = 70
self.knowledge = 20
self.motivation = 60
self.stress = 20
self.money = 50
self.grades = []


def clamp(self):
for attr in ("energy", "knowledge", "motivation", "stress"):
v = getattr(self, attr)
setattr(self, attr, max(0, min(100, v)))
self.money = max(0, self.money)


def study(self):
self.knowledge += 3 + self.motivation * 0.05
self.energy -= 10
self.stress += 5
self.motivation += 1
self.clamp()


def sleep(self):
self.energy += 20
self.stress -= 10
self.motivation += 1
self.clamp()


def relax(self):
self.stress -= 8
self.motivation += 3
self.energy -= 2
self.money -= 5 # отдых стоит денег
self.clamp()


def work(self):
self.money += 20
self.energy -= 15
self.stress += 5
self.motivation -= 2
self.clamp()


def take_exam(self):
grade = min(100, self.knowledge * 0.8 + random.randint(-10, 10))
self.grades.append(grade)
self.stress += 10
self.energy -= 10
self.clamp()




class Simulator:
def __init__(self, student):
self.s = student
self.day = 0


def choose_action(self):
# логика поведения
if self.s.money < 20:
return "work"
if self.s.knowledge < 40:
return "study"
if self.s.stress > 60:
return "relax"
if self.s.energy < 30:
return "sleep"
return random.choice(["study", "relax", "sleep"])


def simulate_year(self):
for _ in range(365):
self.day += 1
action = self.choose_action()
if action == "study": self.s.study()
elif action == "sleep": self.s.sleep()
elif action == "relax": self.s.relax()
elif action == "work": self.s.work()


# экзамены раз в месяц
if self.day % 30 == 0:
self.s.take_exam()


avg = sum(self.s.grades) / len(self.s.grades)
return f"Итоги года: знания={self.s.knowledge:.1f}, деньги={self.s.money}, средняя оценка={avg:.1f}"




if __name__ == "__main__":
s = Student("Alex")
sim = Simulator(s)
print(sim.simulate_year())