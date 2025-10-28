
#開發人員：潘偉翔BrianPan

def rearrange_numbers(num_str: str) -> str:
    # 過濾出奇數與偶數
    odds = [int(n) for n in num_str if int(n) % 2 == 1]
    evens = [int(n) for n in num_str if int(n) % 2 == 0]

    # 奇數降冪、偶數升冪
    odds.sort(reverse=True)
    evens.sort()

    # 合併成結果字串
    return "".join(str(n) for n in odds + evens)

print(rearrange_numbers("123456789456789123456789458412548"))