import numpy as np

s = np.array(list("AGTCAATGGCTAAGCCATTA"))

examples = [
    "ATTCCGAAGTG",
    "TACGCAATCGA",
    "CGTGCTTACAG",
    "GTAATCTGAGC",
    "TGATCAGGCTA",
    "GACCTAAGGAT",
    "TCGATATGCCG"
]

examples = [list(ex) for ex in examples]
examples = np.array(examples)

print(examples.shape)

count_matrix = np.zeros((4, 11))

for i in range(0, examples.shape[1]):
    a, c, t, g = 0, 0, 0, 0
    for j in range(0, examples.shape[0]):
        if examples[j,i] == 'A':
            a += 1
        elif examples[j, i] == 'C':
            c += 1
        elif examples[j, i] == 'T':
            t += 1
        else:
            g += 1
    count_matrix[0, i] = a
    count_matrix[1, i] = c
    count_matrix[2, i] = g
    count_matrix[3, i] = t
    
print(count_matrix)

prob_matrix = count_matrix / count_matrix.sum(axis=0)

print(prob_matrix)

log_matrix = np.log((prob_matrix + 0.0000000001) / 0.25)
print(log_matrix)

for i in range(0, len(s) - 10):
    seq = s[i : i + 11]
    score = 0
    for index, letter in enumerate(seq):
        if letter == 'A':
            score += log_matrix[0, index]
        elif letter == 'C':
            score += log_matrix[1, index]
        elif letter == 'G':
            score += log_matrix[2, index]
        else:
            score += log_matrix[3, index]
    print(f"seq {i} score: {score}")