def brier(pairs):
    return sum((p - y) ** 2 for p, y in pairs) / len(pairs)

def calibration(pairs, bins=10):
    counts, wins, psum = [0] * bins, [0] * bins, [0.0] * bins
    for p, y in pairs:
        i = min(int(p * bins), bins - 1)
        counts[i] += 1
        wins[i] += y
        psum[i] += p
    return [(psum[i] / counts[i], wins[i] / counts[i], counts[i])
            for i in range(bins) if counts[i]]