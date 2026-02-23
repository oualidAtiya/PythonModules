array = [2, 9, -9, 88, 100, -99, 88, 100, -99]

for i in range(len(array) - 1):
    for j in range(i + 1, len(array)):
        if array[i] > array[j]:
            temp = array[i]
            array[i] = array[j]
            array[j] = temp
        j += 1
    i += 1

print(array)
