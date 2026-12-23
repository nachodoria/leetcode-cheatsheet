# Spread numbers into buckets, sort each one. O(n + k) average
def bucket_sort(arr: list) -> list:
    num_buckets = 10
    min_num = min(arr)
    max_num = max(arr)
    # range covered by one bucket
    # FIXED: "or 1" avoids dividing by zero when all values are equal
    bucket_size = (max_num - min_num) / num_buckets or 1
    buckets = [[] for _ in range(num_buckets)]

    for num in arr:
        # which bucket num belongs to
        index = min(int((num - min_num) / bucket_size), num_buckets - 1)
        buckets[index].append(num)

    # sort each bucket and join them
    return [num for bucket in buckets for num in sorted(bucket)]
