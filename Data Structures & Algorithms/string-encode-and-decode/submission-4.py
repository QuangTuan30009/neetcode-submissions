class Solution:

    def encode(self, strs: List[str]) -> str:
        encode = []
        #ý tưởng: chỉnh thành [Độ dài]#[Nội dung chuỗi]
        for s in strs:
            encode.append(f"{len(s)}#{(s)}")
        result = "".join(encode)
        return result
    def decode(self, s: str) -> List[str]:
        decode = []
        i = 0
        while i < len(s):
            #tìm vị trí #
            j = i
            while s[j] != "#":
                j += 1
            #lấy số độ dài chuỗi
            length = int(s[i:j])            
            #cắt lấy chuỗi gốc
            start = j + 1
            end = start + length
            decode.append(s[start:end])

            #cho i tới vị trí chuỗi tiếp theo 
            i = end 

        return decode