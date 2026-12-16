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
            "Y": "Горит желтый",
            "G": "Горит зеленый",
            "B": "Мигает зеленый"
        }

    def process(self, event):
        self.state = self.transitions[self.state][event]

    def get_output(self):
        return self.outputs[self.state]


class MealyMachine:
    def __init__(self):
        self.state = "R"
        self.transitions = {
            "R": {"таймер": ("Y", "Горит желтый"),
                  "кнопка": ("B", "Мигает зеленый")},
            "Y": {"таймер": ("G", "Горит зеленый"),
                  "кнопка": ("B", "Мигает зеленый")},
            "G": {"таймер": ("R", "Горит красный"),
                  "кнопка": ("G", "Горит зеленый")},
            "B": {"таймер": ("G", "Горит зеленый"),
                  "кнопка": ("B", "Мигает зеленый")}
        }

    def process(self, event):
        transition = self.transitions[self.state][event]
        self.state = transition[0]
        return transition[1]


def compare_machines():
    pattern = ["таймер", "кнопка", "таймер", "кнопка",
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

    print("Время работы автомата Мура:", round(moore_time, 6), "с")
    print("Время работы автомата Мили:", round(mealy_time, 6), "с")
    print("Результаты совпадают:", moore_results == mealy_results)
    if moore_time < mealy_time:
        print("Автомат Мура быстрее")
    elif mealy_time < moore_time:
        print("Автомат Мили быстрее")
    else:
        print("Время одинаковое")


def markov(word, verbose=True):
    rules = [
        ("RT", "Y"), ("RK", "B"),
        ("YT", "G"), ("YK", "B"),
        ("GT", "R"), ("GK", "G"),
        ("BT", "G"), ("BK", "B")
    ]
    if verbose:
        print("Начальная строка:", word)
    while True:
        found = False
        for rule in rules:
            if rule[0] in word:
                word = word.replace(rule[0], rule[1], 1)
                if verbose:
                    print(f"{rule[0]} -> {rule[1]}: {word}")
                found = True
                break
        if not found:
            break
    return word


def run_example(events, number):
    print(f"Пример {number}: {events}")
    print("Автоматы:")
    moore = MooreMachine()
    mealy = MealyMachine()
    print(f"Начальное состояние: {moore.state}, выход: '{moore.get_output()}'")

    for i, event in enumerate(events, 1):
        before = moore.state
        moore.process(event)
        after = moore.state
        moore_out = moore.get_output()
        mealy_out = mealy.process(event)

        # Переходы у Мура и Мили совпадают, поэтому показываем один переход
        print(f"Шаг {i}: событие '{event}': {before} -> {after}; выход: '{moore_out}'")

    print(f"Конечное состояние: {moore.state}, выход: '{moore.get_output()}'")

    print("Алгоритм Маркова:")
    markov_word = "R" + "".join("T" if e == "таймер" else "K" for e in events)
    final_state = markov(markov_word, verbose=True)
    markov_result = MooreMachine().outputs[final_state]
    print(f"Конечное состояние: {final_state}, выход: '{markov_result}'")
    print()


print("Результаты измерений:")
compare_machines()
print("\nРезультаты работы двух автоматов и алгоритма Маркова на примерах:")
examples = [
    ["таймер", "таймер", "таймер"],
    ["кнопка"],
    ["кнопка", "таймер"],
    ["таймер", "кнопка", "таймер", "таймер"],
    ["таймер", "таймер", "кнопка", "кнопка", "таймер"]
]
for i, example in enumerate(examples, start=1):
    run_example(example, i)
