class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # #đếm tuần suất 
        # freq = {}
        # for num in nums:
        #     if num in freq:
        #         freq[num] += 1
        #     else:
        #         freq[num] = 1
        # #xếp thành list
        # items = list(freq.items())
        # items.sort(key = lambda x:x[1], reverse = True)

        # #láy phần từ đầu tiên 
        # result = []
        # for i in range(k):
        #     result.append(items[i][0])
        # return result



        #đếm tuần suất 
        freq = {}
        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1

        #xếp thành list rồi sort
        items = list(freq.items())
        items.sort(key=lambda x:x[1], reverse = True)

        #lấy phần tử đầu tiên 
        result = []
        for i in range(k):
            result.append(items[i][0])
        return result



















