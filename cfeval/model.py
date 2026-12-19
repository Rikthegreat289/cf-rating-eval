def p_win(ra, rb, scale=400):
    return 1 / (1 + 10 ** ((rb - ra) / scale))