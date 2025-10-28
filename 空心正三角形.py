#開發人員：潘偉翔BrianPan

def hollow_equilateral_triangle(n: int) -> str:
    if n < 1:
        return ""

    rows = []
    for i in range(1, n + 1):
        # 前導空白，控制正三角形置中
        left_spaces = " " * (n - i)

        if i == 1:
            # 最上面只有一個星號
            line = left_spaces + "*"
        elif i == n:
            # 最底部：每顆星用空格隔開
            line = left_spaces + " ".join("*" for _ in range(n))
        else:
            # 中間：* + 中間空格 + *
            inner_spaces = " " * (2*i - 3)
            line = left_spaces + "*" + inner_spaces + "*"

        rows.append(line)

    return "\n".join(rows)

print(hollow_equilateral_triangle(3))


