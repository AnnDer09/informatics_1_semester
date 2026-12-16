import time


class MooreMachine:
    def __init__(self):
        self.state = "R"
        self.transitions = {
            "R": {"таймер": "Y", "кнопка": "B"},
            "Y": {"таймер": "G", "кнопка": "B"},
            "G": {"таймер": "R", "кнопка": "G"},
            "B": {"таймер": "G", "кнопка": "B"}
        }
        self.outputs = {
            "R": "Горит красный",
            "Y": "Горит жёлтый",
            "G": "Горит зелёный",
            "B": "Мигает зелёный"
        }

    def process(self, event):
        self.state = self.transitions[self.state][event]

    def get_output(self):
        return self.outputs[self.state]


# Шаг 4. Автомат Мили
class MealyMachine:
    def __init__(self):
        self.state = "R"
        self.transitions = {
            "R": {"таймер": ("Y", "Горит жёлтый"),
                  "кнопка": ("B", "Мигает зелёный")},
            "Y": {"таймер": ("G", "Горит зелёный"),
                  "кнопка": ("B", "Мигает зелёный")},
            "G": {"таймер": ("R", "Горит красный"),
                  "кнопка": ("G", "Горит зелёный")},
            "B": {"таймер": ("G", "Горит зелёный"),
                  "кнопка": ("B", "Мигает зелёный")}
        }

    def process(self, event):
        transition = self.transitions[self.state][event]
        self.state = transition[0]
        return transition[1]


def compare_machines():
    pattern = ["кнопка", "кнопка", "таймер", "кнопка",
               "таймер", "таймер", "кнопка", "таймер",
               "таймер", "таймер", "таймер", "таймер"]
    events = (pattern * 1000)[:10000]
    moore = MooreMachine()
    mealy = MealyMachine()

    moore_results = []
    start = time.perf_counter()
    for event in events:
        moore.process(event)
        moore_results.append(moore.get_output())
    moore_time = time.perf_counter() - start

    mealy_results = []
    start = time.perf_counter()
    for event in events:
        mealy_results.append(mealy.process(event))
    mealy_time = time.perf_counter() - start

    print("Время автомата Мура:", round(moore_time, 6), "сек.")
    print("Время автомата Мили:", round(mealy_time, 6), "сек.")
    print("Результаты совпадают:", moore_results == mealy_results)
    if moore_time < mealy_time:
        print("Автомат Мура быстрее")
    elif mealy_time < moore_time:
        print("Автомат Мили быстрее")
    else:
        print("Время одинаковое")
        

def markov(word):
    rules = [
        ("RT", "Y"), ("RK", "B"),
        ("YT", "G"), ("YK", "B"),
        ("GT", "R"), ("GK", "G"),
        ("BT", "G"), ("BK", "B")
    ]
    print("Начальная строка:", word)
    while True:
        found = False
        for rule in rules:
            if rule[0] in word:
                word = word.replace(rule[0], rule[1], 1)
                print(rule[0], "->", rule[1], ":", word)
                found = True
                break
        if not found:
            break
    return word


if __name__ == "__main__":
    events = ["таймер", "кнопка", "таймер", "таймер"]
    moore = MooreMachine()
    mealy = MealyMachine()
    print("Входные сигналы: ", ", ".join(events))
    print("Автомат Мура")
    print(moore.get_output())
    for event in events:
        moore.process(event)
        print(moore.get_output())
    print("\nАвтомат Мили")
    for event in events:
        print(mealy.process(event))
    print("\nСравнение")
    compare_machines()
    print("\nАлгоритм Маркова")
    result = markov("RTKTT")
    outputs = MooreMachine().outputs
    print("Конечное состояние:", result)
    print("Выходное действие:", outputs[result])
