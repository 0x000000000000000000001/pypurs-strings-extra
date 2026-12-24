# pypurs: raw
def levenshtein(str1):
    def _g(str2):
        len1 = len(str1)
        len2 = len(str2)
        if len1 == 0:
            return len2
        if len2 == 0:
            return len1
        prev_row = list(range(len2 + 1))
        for i, c1 in enumerate(str1):
            next_col = i + 1
            for j, c2 in enumerate(str2):
                cur_col = next_col
                sub_cost = prev_row[j] + (0 if c1 == c2 else 1)
                ins_cost = cur_col + 1
                del_cost = prev_row[j + 1] + 1
                next_col = sub_cost if sub_cost <= ins_cost else ins_cost
                if del_cost < next_col:
                    next_col = del_cost
                prev_row[j] = cur_col
            prev_row[len2] = next_col
        return next_col

    return _g


def sorensenDiceCoefficient(left_s):
    def _g(right_s):
        if len(left_s) < 2 or len(right_s) < 2:
            return 0.0
        bigrams: dict[str, int] = {}
        for i in range(len(left_s) - 1):
            bg = left_s[i : i + 2]
            bigrams[bg] = bigrams.get(bg, 0) + 1
        inter = 0
        for j in range(len(right_s) - 1):
            bg = right_s[j : j + 2]
            cnt = bigrams.get(bg, 0)
            if cnt > 0:
                bigrams[bg] = cnt - 1
                inter += 1
        return (2.0 * inter) / (len(left_s) + len(right_s) - 2)

    return _g
