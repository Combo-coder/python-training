lst = ["a", "abb", "sad", "ooaaesdfe", "sfsdfde", "sfsd", "sfsdf", "qwsfsdfrew"]

def occur_with_prev(lst):
    
    prev_word = lst[-2]
    prev_word_length = len(prev_word)
    last_word = lst[-1]
    indexes = all_indexes(last_word, prev_word[0])

    if len(indexes) > 0:

        for index in indexes:
            new_word = check(last_word, prev_word_length, index)
            if new_word is None:
                print("false! word not in")
                return False

            if new_word == prev_word:
                print("True! it's equals and the word is : ", new_word)
                return True

            else:
                
                print('word not equals!')

        return False
    else:
        print("False, index not in")
        return False



    
    
def check(word, searching_word_len, index):

    if (len(word) - index) >= searching_word_len:
        substr = word[index:index + searching_word_len]
        return substr
    else:
        return None

def all_indexes(list_math, value_match):
    indexes = []
    for ind, value in enumerate(list_math):
        if value == value_match:
            indexes.append(ind)

    return indexes



occur_with_prev(lst)