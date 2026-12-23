# Simulates parallel sorting on a hypercube. For illustration only
# WARNING: this code (from the source site) does NOT sort correctly and
# can lose items. Read it for the idea only, do not use it.
def cube_sort(arr: list, processors: int) -> None:
    n = len(arr)
    subarrays = []
    subarray_size = n // processors  # items per processor

    for i in range(processors):
        subarray = arr[i * subarray_size : (i + 1) * subarray_size]
        subarrays.append(subarray)

    for subarray in subarrays:
        subarray.sort()  # each processor sorts its own part

    # one round per cube dimension
    for dimension in range(processors.bit_length() - 1):
        for i in range(processors):
            partner = i ^ (1 << dimension)  # neighbor along this dimension
            if i < partner:
                merged = subarrays[i] + subarrays[partner]
            else:
                merged = subarrays[partner] + subarrays[i]
            merged.sort()  # merge both parts
            subarrays[i] = merged[:subarray_size]  # smaller half stays low
            subarrays[partner] = merged[subarray_size:]  # bigger half goes high

    # join everything back
    arr[:] = [num for subarray in subarrays for num in subarray]
