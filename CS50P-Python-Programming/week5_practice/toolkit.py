"""
CS50P Week 5 Unit Tests 练习项目文件

包含 4 个可独立测试的纯函数（通过 return 返回结果，不含 print 副作用），
涵盖：默认值、边界值、布尔判断，以及 ValueError / TypeError 异常场景。
"""


def format_greeting(name="world"):
    """返回格式化后的问候语。

    规则：
    - 默认参数 name="world"，返回 "Hello, world!"
    - 自动去除 name 首尾空格
    - 如果去除空格后为空字符串，回退使用 "world"
    """
    cleaned = name.strip()
    if not cleaned:
        cleaned = "world"
    return f"Hello, {cleaned}!"


def calculate_discount(price, percent):
    """计算商品折后价（保留两位小数）。

    规则：
    - price 必须 >= 0，否则抛出 ValueError
    - percent 表示减价百分比（例如 20 表示减价 20%，即打 8 折），
      范围必须在 0 ~ 100，否则抛出 ValueError
    - 返回四舍五入到两位小数的结果
    """
    if price < 0:
        raise ValueError("price cannot be negative")
    if percent < 0 or percent > 100:
        raise ValueError("percent must be between 0 and 100")
    return round(price * (1 - percent / 100), 2)


def get_grade(score):
    """将 0 ~ 100 的分数转换为等级字母。

    规则：
    - 非数字类型（含 bool）抛出 TypeError
    - 小于 0 或大于 100 抛出 ValueError
    - 90~100 -> "A"
    - 80~89.99 -> "B"
    - 70~79.99 -> "C"
    - 60~69.99 -> "D"
    - 0~59.99 -> "F"
    """
    if isinstance(score, bool) or not isinstance(score, (int, float)):
        raise TypeError("score must be a number")
    if score < 0 or score > 100:
        raise ValueError("score must be between 0 and 100")

    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def is_valid_username(username):
    """校验用户名是否合法，返回 True 或 False。

    规则：
    - 必须是字符串，长度在 3 ~ 16 之间（含边界）
    - 必须以英文字母开头
    - 只能包含英文字母、数字或下划线 '_'
    """
    if not isinstance(username, str):
        return False
    if not (3 <= len(username) <= 16):
        return False
    if not username[0].isascii() or not username[0].isalpha():
        return False
    return all(ch.isascii() and (ch.isalnum() or ch == "_") for ch in username)


def main():
    print(format_greeting())
    print(format_greeting("CS50P"))
    print("折后价:", calculate_discount(199, 20))
    print("等级:", get_grade(88))
    print("用户名合法:", is_valid_username("alice_01"))


if __name__ == "__main__":
    main()
