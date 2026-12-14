def determine_symbol(dictionary, coordinate):
    if coordinate not in dictionary.keys():
        return ("?", 0)
    list_of_values = dictionary[coordinate]
    frequency = {}
    for element in list_of_values:
        frequency[element[1]] = frequency.get(element[1], 0) + 1
    voices = len(dictionary[coordinate])
    max_element = max(frequency, key=frequency.get)
    if (frequency[max_element] / voices) > 0.5:
        return (max_element[0], voices)
    return ("?", voices)


def main():
    h, w, n = map(int, input().split())
    print(str(h), str(w), str(n))
    dictionary = {}
    for i in range(n):
        string = input().split()
        coordinates = (string[0], string[1])
        station = string[2]
        value = string[3]
        dict_set = dictionary.get((coordinates), set())
        dict_set.add((station, value))
        dictionary[string[0], string[1]] = dict_set
    # print(dictionary)
    pixels_to_repeat = []
    for i in range(h):
        string = ""
        for j in range(w):
            result = determine_symbol(dictionary, (str(i), str(j)))
            if result[0] == "?": pixels_to_repeat.append((i, j, result[1]))
            string += result[0]
        print(string)

    if pixels_to_repeat is not []:
        print("Повторить:")
        ordered_pixels_to_repeat = sorted(pixels_to_repeat, key=lambda voice: voice[2])
        for message in ordered_pixels_to_repeat:
            print(f"{message[0]} {message[1]} {message[2]}")
    else: print("Повторить: нет")

main()