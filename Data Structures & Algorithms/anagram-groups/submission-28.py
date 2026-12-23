class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # we have a dictionary of an array of counts -> array of words
        # we traverse through the list of words and count its characters and see if it matches any of the keys in the dictionary

        countsToWords = {}

        for word in strs:
            count = [0] * 26

            for char in word.lower():
                if 'a' <= char <= 'z':
                    count[ord(char) - ord('a')] += 1
            
            key = str(count)

            if key in countsToWords:
                countsToWords[key].append(word)
            else:
                countsToWords[key] = [word]

        return list(countsToWords.values())
        