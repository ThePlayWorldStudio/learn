import re
import copy

def lukasiewicz_implication(a, b):
    return min(1.0, 1.0 - a + b)

def bounded_product(a, b):
    return max(0.0, a + b - 1.0)

def parse_input(filename):
    facts = {}
    rules = []

    with open(filename, 'r', encoding='utf-8') as f:
        lines = [line.strip() for line in f if line.strip()]

    for line in lines:
        # Парсинг фактов (множеств)
        if '=' in line and '{' in line:
            name_part, set_part = line.split('=')
            name = name_part.strip()
            # Извлекаем пары <элемент, степень>
            pairs = re.findall(r'<([^,]+),([^>]+)>', set_part)
            facts[name] = {k.strip(): float(v.strip()) for k, v in pairs}
        # Парсинг правил
        elif '~>' in line:
            left, right = line.split('~>')
            rules.append((left.strip(), right.strip()))

    return facts, rules

def build_implication_matrix(A_set, B_set):
    matrix = {}
    for x, a_val in A_set.items():
        matrix[x] = {}
        for y, b_val in B_set.items():
            matrix[x][y] = lukasiewicz_implication(a_val, b_val)
    return matrix

def print_matrix(matrix, rule_str):
    print(f"\nМатрица импликации для {rule_str}:")
    x_keys = list(matrix.keys())
    y_keys = list(matrix[x_keys[0]].keys())

    # Заголовок
    print("    " + " ".join(f"{y:4}" for y in y_keys))
    for x in x_keys:
        row = [f"{matrix[x][y]:.1f}" for y in y_keys]
        print(f"{x:2}  " + "  ".join(row))

def apply_inference(A_prime, impl_matrix):
    B_prime = {}
    x_keys = list(impl_matrix.keys())
    y_keys = list(impl_matrix[x_keys[0]].keys())

    for y in y_keys:
        supremum = 0.0
        for x in x_keys:
            a_val = A_prime.get(x, 0.0) # Если элемента нет, степень 0
            impl_val = impl_matrix[x][y]
            val = bounded_product(a_val, impl_val)
            if val > supremum:
                supremum = val
        B_prime[y] = round(supremum, 2)
    return B_prime

def set_to_string(s_dict):
    pairs = [f"<{k},{v:.1f}>" for k, v in s_dict.items()]
    return "{" + ",".join(pairs) + "}"

def main():
    # Файл должен лежать в той же папке
    facts, rules = parse_input('input.txt')

    matrices = {}
    for left, right in rules:
        if left in facts and right in facts:
            matrices[(left, right)] = build_implication_matrix(facts[left], facts[right])
            print_matrix(matrices[(left, right)], f"{left}(x)~>{right}(y)")

    derived_facts = copy.deepcopy(facts)
    iteration = 1
    added_new = True

    print("\nВыходные данные (результаты логического вывода):")

    while added_new:
        added_new = False
        new_facts_this_round = {}

        for fact_name, fact_set in list(derived_facts.items()):
            for (left_rule, right_rule), matrix in matrices.items():
                # Проверяем, совпадают ли домены (ключи x/y)
                fact_keys = set(fact_set.keys())
                rule_left_keys = set(matrix.keys())

                # Если факт относится к предпосылке правила
                if fact_keys == rule_left_keys:
                    new_set = apply_inference(fact_set, matrix)
                    new_set_str = set_to_string(new_set)

                    # Проверяем, выводили ли мы уже точно такое же множество
                    exists = False
                    for existing_name, existing_set in derived_facts.items():
                        if set_to_string(existing_set) == new_set_str:
                            exists = True
                            break

                    if not exists and new_set_str not in [set_to_string(s) for s in new_facts_this_round.values()]:
                        new_name = f"_{iteration}"
                        new_facts_this_round[new_name] = new_set
                        print(f"{{ {fact_name}, {left_rule}(x)~>{right_rule}(y) }} |- {new_name} = {new_set_str}")
                        iteration += 1
                        added_new = True

        derived_facts.update(new_facts_this_round)

if __name__ == "__main__":
    main()
