def count_pairs(arr, k):
    arr.sort()
    n = len(arr)
    left, right = 0, n - 1
    count = 0
    
    while left < right:
        if arr[left] + arr[right] > k:
            count += (right - left)   # semua pasangan dari left..right-1 dengan right valid
            right -= 1
        else:
            left += 1
    return count

# --- MAIN PROGRAM ---
if __name__ == "__main__":
    n, k = map(int, input().split())
    arr = list(map(int, input().split()))
    result = count_pairs(arr, k)
    print(result)
