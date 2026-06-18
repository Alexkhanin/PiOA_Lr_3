import numpy as np


RANDOM_INDEX = {
    1: 0.00,
    2: 0.00,
    3: 0.58,
    4: 0.90,
    5: 1.12,
    6: 1.24,
    7: 1.32,
    8: 1.41,
    9: 1.45,
    10: 1.49
}


def input_int(text, min_value=None, max_value=None):
    while True:
        try:
            value = int(input(text))

            if min_value is not None and value < min_value:
                print("Слишком маленькое значение")
                continue

            if max_value is not None and value > max_value:
                print("Слишком большое значение")
                continue

            return value

        except ValueError:
            print("Введите целое число")


def input_names(title, count):
    names = []

    for i in range(count):
        name = input(f"Введите {title} {i + 1}: ")

        while name == "":
            name = input(f"Введите {title} {i + 1}: ")

        names.append(name)

    return names


def input_saaty_value(first, second):
    while True:
        value = input_int(f"{first} и {second}, значение от -9 до 9 без 0: ")

        if value == 0:
            print("0 вводить нельзя")
            continue

        if abs(value) > 9:
            print("Значение должно быть от -9 до 9")
            continue

        return value


def create_pairwise_matrix(names):
    size = len(names)
    matrix = np.ones((size, size))

    for i in range(size):
        for j in range(i + 1, size):
            value = input_saaty_value(names[i], names[j])

            if value > 0:
                matrix[i][j] = value
                matrix[j][i] = 1 / value
            else:
                matrix[i][j] = 1 / abs(value)
                matrix[j][i] = abs(value)

    return matrix


def normalize_matrix(matrix):
    column_sums = matrix.sum(axis=0)
    normalized_matrix = matrix / column_sums
    priority_vector = normalized_matrix.mean(axis=1)

    return priority_vector


def calculate_consistency(matrix, priority_vector):
    size = len(matrix)

    if size <= 2:
        return 0

    weighted_sum = matrix @ priority_vector
    lambda_vector = weighted_sum / priority_vector
    lambda_max = lambda_vector.mean()

    consistency_index = (lambda_max - size) / (size - 1)
    random_index = RANDOM_INDEX.get(size, 1.49)

    if random_index == 0:
        return 0

    consistency_ratio = consistency_index / random_index

    return consistency_ratio


def run_ahp(criteria, alternatives):
    print("Заполните матрицу критериев")
    criteria_matrix = create_pairwise_matrix(criteria)
    criteria_weights = normalize_matrix(criteria_matrix)

    cr = calculate_consistency(criteria_matrix, criteria_weights)
    print("CR критериев:", cr)

    alternative_vectors = []

    for criterion in criteria:
        print("Заполните матрицу альтернатив для критерия:", criterion)

        alternative_matrix = create_pairwise_matrix(alternatives)
        alternative_weights = normalize_matrix(alternative_matrix)

        cr_alt = calculate_consistency(alternative_matrix, alternative_weights)
        print("CR альтернатив:", cr_alt)

        alternative_vectors.append(alternative_weights)

    alternatives_matrix = np.array(alternative_vectors).T
    final_scores = alternatives_matrix @ criteria_weights

    return final_scores


def main():
    print("Метод анализа иерархий")
    print("1 - выбор работы")
    print("2 - выбор университета")
    print("3 - свой вариант")

    mode = input_int("Выберите режим: ", 1, 3)

    if mode == 1:
        criteria = [
            "Зарплата",
            "Карьерный рост",
            "Условия труда",
            "Удаленность",
            "Стабильность компании"
        ]

        alternatives = [
            "IT-компания",
            "Банк",
            "Государственная организация"
        ]

    elif mode == 2:
        criteria = [
            "Репутация",
            "Стоимость обучения",
            "Качество преподавания",
            "Общежитие",
            "Перспективы трудоустройства"
        ]

        alternatives = [
            "МАИ",
            "ВШЭ",
            "МГТУ"
        ]

    else:
        criteria_count = input_int("Количество критериев: ", min_value=5)
        alternatives_count = input_int("Количество альтернатив: ", min_value=3)

        criteria = input_names("критерий", criteria_count)
        alternatives = input_names("альтернативу", alternatives_count)

    final_scores = run_ahp(criteria, alternatives)

    print("Результаты:")

    for i in range(len(alternatives)):
        print(alternatives[i], final_scores[i])

    best_index = np.argmax(final_scores)

    print("Лучший вариант:", alternatives[best_index])


if __name__ == "__main__":
    main()