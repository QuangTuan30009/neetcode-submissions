class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        #ý tưởng: chỉnh thành [Độ dài]#[Nội dung chuỗi]
        for s in strs:
            res.append(f"{len(s)}#{(s)}")
        result = "".join(res)
        return result
    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        #tìm vị trí #
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
                #lấy độ dài chuỗi
                length = int(s[i:j]) 
            #cắt lấy chuỗi gốc
            start = j + 1
            end = start + length 
            res.append(s[start:end])           
            #cho i tới vị trí chuỗi tiếp theo
            i = end
        return res
