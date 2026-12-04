import numpy as np

s0 = 'ACGTATCGATTCGATATCATACACGTAT'
s1 = 'ACGTAATCCTATCTTACTATTCTACTCAGTCCC'

obs_matrix = np.zeros((4, 4))
exp_matrix = np.zeros((4, 4))

for i in range(len(s0) - 1):
    j = i + 1
    if s0[i] == 'A':
        f_index = 0
    elif s0[i] == 'C':
        f_index = 1
    elif s0[i] == 'G':
        f_index = 2
    else:
        f_index = 3
    
    if s0[j] == 'A':
        t_index = 0
    elif s0[j] == 'C':
        t_index = 1
    elif s0[j] == 'G':
        t_index = 2
    else:
        t_index = 3
        
    obs_matrix[f_index, t_index] += 1
    

for i in range(len(s1) - 1):
    j = i + 1
    if s1[i] == 'A':
        f_index = 0
    elif s1[i] == 'C':
        f_index = 1
    elif s1[i] == 'G':
        f_index = 2
    else:
        f_index = 3
    
    if s1[j] == 'A':
        t_index = 0
    elif s1[j] == 'C':
        t_index = 1
    elif s1[j] == 'G':
        t_index = 2
    else:
        t_index = 3
        
    exp_matrix[f_index, t_index] += 1
    

obs_matrix += 0.0000001
exp_matrix += 0.0000001

obs_matrix = obs_matrix / obs_matrix.sum(axis=1, keepdims=True)
exp_matrix = exp_matrix / exp_matrix.sum(axis=1, keepdims=True)

print(obs_matrix)
print(exp_matrix)

llm = np.log2(obs_matrix / exp_matrix)

print(llm)