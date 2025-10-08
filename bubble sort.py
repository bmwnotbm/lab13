
class BubbleSorter:
    def __init__(self, data_list):
        self.data = data_list
    def display(self):
        print(f"Current data: {self.data}")

    def sort(self):

        n = len(self.data)
        for i in range(1, n + 1):
            for j in range(n - 1, i - 1, -1):
                if self.data[j] < self.data[j - 1]:
                    self.data[j], self.data[j - 1] = self.data[j - 1], self.data[j]
            print(f"After round {i + 1}: {self.data}")


if __name__ == "__main__":
    nums = [64, 34, 25, 12, 22, 11, 90]
    sorter = BubbleSorter(nums)

    print("Before sorting:")
    sorter.display()

    sorter.sort()

    print("After sorting:")
    sorter.display()