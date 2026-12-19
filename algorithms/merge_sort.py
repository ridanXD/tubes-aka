"""Merge Sort stabil untuk daftar dictionary mobil."""


def merge_sort(data, ascending=True):
    """Urutkan data menurut selling_price; ubah dan kembalikan list asal."""

    def sort(items):
        if len(items) <= 1:
            return items

        middle = len(items) // 2
        left = sort(items[:middle])
        right = sort(items[middle:])
        merged = []
        i = j = 0

        while i < len(left) and j < len(right):
            left_price = left[i]["selling_price"]
            right_price = right[j]["selling_price"]
            take_left = (left_price <= right_price if ascending
                         else left_price >= right_price)
            if take_left:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1

        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged

    data[:] = sort(data)
    return data
