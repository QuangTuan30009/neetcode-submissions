class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #đề bài: tích của tất cả các phần tử trong mảng nums ngoại 
        #trừ nums[i]
        n = len(nums)
        post = [1] * n
        pre = [1] * n
        #tính prefix: từ trái sang phải 
        for  i in range(1, n):
            pre[i] = pre[i -1] * nums[i -1]

        #tính postfix: phải sang trái
        for i in range(n -2, -1, -1):
            post[i] = post[i + 1] * nums[i + 1]
        #tính tích 2 cái post và pre
        res = [0] * n
        for i in range(n):
            res[i] = pre[i] * post[i]
        return res
