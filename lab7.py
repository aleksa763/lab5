from collections import defaultdict


def group_anagrams(words):
    anagram_groups = defaultdict(list)

    for word in words:

        sorted_word = ''.join(sorted(word.lower()))
        anagram_groups[sorted_word].append(word)


    return list(anagram_groups.values())



words = ["eat", "tea", "tan", "ate", "nat", "bat"]
print(group_anagrams(words))
