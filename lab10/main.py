def hook_sort(hooks): # сортирует список из крючков
    for i in range(len(hooks)):
        min = i
        for j in range(i, len(hooks)):
            if hooks[j][1] < hooks[min][1]:
                min = j
        hooks[i], hooks[min] = hooks[min], hooks[i]
    return hooks

def appropriate_length(hooks, paintings_n): # выбирает наибольшее минимальное расстояние
    left = 0 # гарантированно выполнимая граница
    right = hooks[-1][1] - hooks[0][1] + 1 # гарантированно невыполнимая граница
    while True:
        middle = (left + right) // 2    
        if greedy_select(hooks, paintings_n, middle):
            left = middle
        else: right = middle
        if right - left <= 1: return left

def greedy_select(hooks, paintings_n, d, isoutput=False, output=None): # отбирает наилучший план расстановки
    appropriate_hooks = 1
    if isoutput: output.append(hooks[0])
    comparing_value = hooks[0][1]
    for i in range(len(hooks) - 1):
        if (hooks[i + 1][1] - comparing_value) >= d: 
            appropriate_hooks += 1
            if isoutput: output.append(hooks[i + 1])
            comparing_value = hooks[i + 1][1]
        if appropriate_hooks == paintings_n:
            return True
    return False

def main():
    hooks_n, paintings_n = [int(i) for i in input().split()]
    hooks = []
    for i in range(hooks_n):
        input_mark = input().split()
        hook_tuple = (input_mark[0], int(input_mark[1]))
        hooks.append(hook_tuple)
    hook_sort(hooks)
    chosen_length = appropriate_length(hooks, paintings_n)
    print(f"Расстояние: {chosen_length} см")
    output = []
    greedy_select(hooks, paintings_n, chosen_length, True, output)
    for i in range(len(output)):
        print(output[i][0], output[i][1])

main()