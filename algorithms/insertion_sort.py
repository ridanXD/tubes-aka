
def insertion_sort(data, ascending=True):
    n = len(data)

    for i in range(1, n):
        key = data[i]
        j = i - 1

        while j >= 0:
            if ascending:
                condition = data[j]["selling_price"] > key["selling_price"]
            else:
                condition = data[j]["selling_price"] < key["selling_price"]

            if not condition:
                break

            data[j + 1] = data[j]
            j -= 1

        data[j + 1] = key

    return data
