class SortingAlgorithms:
    """Class containing all sorting algorithm implementations"""
    
    def sort(self, algorithm, arr):
        """Route to appropriate sorting algorithm and return sorted indices"""
        if algorithm == "Bubble Sort":
            return self.bubble_sort_indices(arr)
        elif algorithm == "Selection Sort":
            return self.selection_sort_indices(arr)
        elif algorithm == "Insertion Sort":
            return self.insertion_sort_indices(arr)
        elif algorithm == "Merge Sort":
            return self.merge_sort_indices(arr)
        elif algorithm == "Quick Sort":
            return self.quick_sort_indices(arr)
        elif algorithm == "Hybrid Merge Sort":
            return self.hybrid_merge_sort_indices(arr)
        elif algorithm == "Counting Sort":
            return self.counting_sort_indices(arr)
        elif algorithm == "Radix Sort":
            return self.radix_sort_indices(arr)
        elif algorithm == "Bucket Sort":
            return self.bucket_sort_indices(arr)
        else:
            return list(range(len(arr)))

    def _get_indices(self, arr, sorted_arr):
        """Helper to convert sorted array back to original indices"""
        indices = []
        temp = sorted_arr.copy()
        for item in temp:
            for i, val in enumerate(arr):
                if val == item and i not in indices:
                    indices.append(i)
                    break
        return indices

    def bubble_sort_indices(self, arr):
        a = arr.copy()
        n = len(a)
        for i in range(n - 1):
            for j in range(n - i - 1):
                if a[j] > a[j + 1]:
                    a[j], a[j + 1] = a[j + 1], a[j]
        return self._get_indices(arr, a)

    def selection_sort_indices(self, arr):
        a = arr.copy()
        n = len(a)
        for i in range(n):
            min_idx = i
            for j in range(i + 1, n):
                if a[j] < a[min_idx]:
                    min_idx = j
            a[i], a[min_idx] = a[min_idx], a[i]
        return self._get_indices(arr, a)

    def insertion_sort_indices(self, arr):
        a = arr.copy()
        for i in range(1, len(a)):
            key = a[i]
            j = i - 1
            while j >= 0 and a[j] > key:
                a[j + 1] = a[j]
                j -= 1
            a[j + 1] = key
        return self._get_indices(arr, a)

    def merge_sort_indices(self, arr):
        sorted_arr = self.merge_sort(arr)
        return self._get_indices(arr, sorted_arr)

    def merge_sort(self, arr):
        if len(arr) <= 1:
            return arr
        mid = len(arr) // 2
        left = self.merge_sort(arr[:mid])
        right = self.merge_sort(arr[mid:])
        return self._merge(left, right)

    def _merge(self, left, right):
        merged = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged

    def quick_sort_indices(self, arr):
        sorted_arr = self.quick_sort(arr)
        return self._get_indices(arr, sorted_arr)

    def quick_sort(self, arr):
        if len(arr) <= 1:
            return arr
        pivot = arr[len(arr) // 2]
        left = [x for x in arr if x < pivot]
        mid = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]
        return self.quick_sort(left) + mid + self.quick_sort(right)

    def hybrid_merge_sort_indices(self, arr):
        sorted_arr = self.hybrid_merge_sort(arr)
        return self._get_indices(arr, sorted_arr)

    def hybrid_merge_sort(self, arr, threshold=10):
        if len(arr) <= threshold:
            return self.insertion_sort(arr)
        mid = len(arr) // 2
        left = self.hybrid_merge_sort(arr[:mid], threshold)
        right = self.hybrid_merge_sort(arr[mid:], threshold)
        return self._merge(left, right)

    def insertion_sort(self, arr):
        a = arr.copy()
        for i in range(1, len(a)):
            key = a[i]
            j = i - 1
            while j >= 0 and a[j] > key:
                a[j + 1] = a[j]
                j -= 1
            a[j + 1] = key
        return a

    def counting_sort_indices(self, arr):
        sorted_arr = self.counting_sort(arr)
        return self._get_indices(arr, sorted_arr)

    def counting_sort(self, arr):
        if not arr:
            return arr
        try:
            arr = [int(x) for x in arr]
        except:
            return sorted(arr)
        min_val = min(arr)
        max_val = max(arr)
        count = [0] * (max_val - min_val + 1)
        for num in arr:
            count[num - min_val] += 1
        sorted_arr = []
        for i, c in enumerate(count):
            sorted_arr.extend([i + min_val] * c)
        return sorted_arr

    def radix_sort_indices(self, arr):
        sorted_arr = self.radix_sort(arr)
        return self._get_indices(arr, sorted_arr)

    def radix_sort(self, arr):
        try:
            arr = [int(x) for x in arr]
        except:
            return sorted(arr)
        max_num = max(arr)
        exp = 1
        while max_num // exp > 0:
            arr = self._counting_sort_for_radix(arr, exp)
            exp *= 10
        return arr

    def _counting_sort_for_radix(self, arr, exp):
        n = len(arr)
        output = [0] * n
        count = [0] * 10
        for i in range(n):
            index = (arr[i] // exp) % 10
            count[index] += 1
        for i in range(1, 10):
            count[i] += count[i - 1]
        i = n - 1
        while i >= 0:
            index = (arr[i] // exp) % 10
            output[count[index] - 1] = arr[i]
            count[index] -= 1
            i -= 1
        return output

    def bucket_sort_indices(self, arr):
        sorted_arr = self.bucket_sort(arr)
        return self._get_indices(arr, sorted_arr)

    def bucket_sort(self, arr, bucket_size=5):
        try:
            arr = [float(x) for x in arr]
        except:
            return sorted(arr)
        if len(arr) == 0:
            return arr
        min_val, max_val = min(arr), max(arr)
        bucket_count = int((max_val - min_val) // bucket_size + 1)
        buckets = [[] for _ in range(bucket_count)]
        for num in arr:
            index = int((num - min_val) // bucket_size)
            buckets[index].append(num)
        sorted_arr = []
        for b in buckets:
            sorted_arr.extend(self.insertion_sort(b))
        return sorted_arr