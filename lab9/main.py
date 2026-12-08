import math

def analyze(levels, threshold):
    equal_level_entire = 0
    s = 0
    min_level = levels[0]
    max_level = levels[0]
    loud_seconds = 0
    first_loud_second = None
    last_loud_second = None
    the_longest_fragment = None
    streak = 0
    max_streak = 0
    s_longest = 0
    equal_level = 0
    for index, value in enumerate(levels):

        q = 10 ** (value / 10)
        s += q

        
        if value < min_level:
            min_level = value
        
        if value > max_level:
            max_level = value
        
        if value >= threshold:
            if loud_seconds == 0:
                first_loud_second = index
            loud_seconds += 1
            last_loud_second = index

        if value >= threshold:
            streak += 1
            q_longest = 10 ** (value / 10)
            s_longest += q_longest
        else:      
            if streak > max_streak:
                max_streak = streak
                the_longest_fragment = (index - max_streak, index - 1)
                equal_level = 10 * math.log10(s_longest / max_streak)
            streak = 0
            q_longest = 0
            s_longest = 0

    if streak > max_streak:
        max_streak = streak
        the_longest_fragment = (len(levels) - max_streak, len(levels) - 1)
        equal_level = 10 * math.log10(s_longest / max_streak)

    equal_level_entire = 10 * math.log10(s / len(levels))
    
    if loud_seconds == 0:
        first_loud_second = last_loud_second = equal_level = "нет"
        return f"""Уровень: от {min_level:.1f} до {max_level:.1f} дБ
Эквивалентный уровень всей записи: {equal_level_entire:.1f} дБ
Громких секунд: {loud_seconds}
Первая громкая секунда: {first_loud_second}
Последняя громкая секунда: {last_loud_second}
Самый длинный фрагмент: нет
Эквивалентный уровень фрагмента: {equal_level}"""
        
    return f"""Уровень: от {min_level:.1f} до {max_level:.1f} дБ
Эквивалентный уровень всей записи: {equal_level_entire:.1f} дБ
Громких секунд: {loud_seconds}
Первая громкая секунда: {first_loud_second}
Последняя громкая секунда: {last_loud_second}
Самый длинный фрагмент: {the_longest_fragment[0]}-{the_longest_fragment[1]}
Эквивалентный уровень фрагмента: {equal_level:.1f} дБ"""


def main():
    threshold = int(input())
    string_input = input()
    if (string_input.isspace()) or (string_input == ""):
        print("Нет записи")
        exit()
    else: levels = [float(i) for i in string_input.split()]

    print(analyze(levels, threshold))

main()
