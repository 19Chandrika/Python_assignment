# 46. Filter Characters from a String 
def filterCharacters(target, reference):
    ref_set = set(reference)

    result = ""

    for char in target:
        if char not in ref_set:
            result += char

    return result

target = input("Enter target string: ")
reference = input("Enter reference string: ")
print("Result:", filterCharacters(target, reference))