def add_quiz_answer(answer, collected=[]):
    collected.append(answer)
    return collected


def calculate_custom_score(expression):
    return eval(expression)
