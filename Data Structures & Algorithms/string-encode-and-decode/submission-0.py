class Solution:
    def encode(self, strs: list[str]) -> str:
        # return ','.join(strs)
        encoded = []
        for s in strs:
            encoded.append(str(len(s)) + "$" + s)
        return "".join(encoded)

    def decode(self, s: str) -> list[str]:
        decoded = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "$":
                j += 1
            word_len = int(s[i:j])
            word = s[j + 1 : j + 1 + word_len]
            decoded.append(word)
            i = j + 1 + word_len
        return decoded