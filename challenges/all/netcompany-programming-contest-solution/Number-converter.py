correspondenceString = r"""0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz/-"""

def convert(number = '10', baseFrom = 10, baseTo = 10):
    convertedToBase10 = convertToBase10(number, baseFrom)
    return convertToBase(convertedToBase10, baseTo)


def convertToBase10(number = "10", baseFrom = 10, correspondenceString = correspondenceString):
    baseFrom = int(baseFrom)
    charToNumCorrespondence = {j:i for i, j in enumerate(correspondenceString)}
    convertedBase10 = 0

    for num, char in enumerate(reversed(str(number))):
        convertedBase10 += int(charToNumCorrespondence[char]) * (baseFrom ** num)
    
    return convertedBase10



def convertToBase(number = "10", baseTo = 10, correspondenceString = correspondenceString):
    baseTo = int(baseTo)
    numToCharCorrespondence = {i:j for i, j in enumerate(correspondenceString)}
    convertedNum = ""

    while number != 0:
        remainder = number % baseTo
        corresponding = numToCharCorrespondence[remainder]
        convertedNum += str(corresponding)
        number //= baseTo

    return convertedNum[::-1]

def NumberConverter(a):
    # Type your code here
    s = 10;
    if a[1] == "BIN":
        s = 2
    if a[1] == "OCT":
        s = 8
    if a[1] == "HEX":
        s = 16
    d = 10;
    if a[2] == "BIN":
        d = 2
    if a[2] == "OCT":
        d = 8
    if a[2] == "HEX":
        d = 16
    return convert(a[0], s, d);
    
    
