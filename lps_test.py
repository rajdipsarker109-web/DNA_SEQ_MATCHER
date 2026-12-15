
# LPS ARRAY GENERATOR

pattern = "ATAT"

lps = [0] * len(pattern)

length = 0
i = 1

while i < len(pattern):

    if pattern[i] == pattern[length]:

        length += 1
        lps[i] = length
        i += 1

    else:

        if length != 0:
            length = lps[length - 1]

        else:
            lps[i] = 0
            i += 1

print("Pattern:", pattern)
print("LPS Array:", lps)
