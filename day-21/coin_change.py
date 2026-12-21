"""Day 21: 动态规划——零钱兑换。

给定硬币面额 coins（每种无限枚）和金额 amount，求凑出该金额最少
需要几枚硬币；凑不出返回 -1。金额为 0 时需要 0 枚。

核心想法：自底向上填表。dp[x] 表示凑出金额 x 的最少硬币数，
dp[0] = 0；对每个 x，试遍所有不超过 x 的面额 c，
dp[x] = min(dp[x - c] + 1)。填到 amount 即可，仍是无穷大说明凑不出。
这是继 Day 13 最大子数组、Day 14 爬楼梯之后又一个经典 DP：
大问题拆成小问题，答案查表复用。
附带进阶版本：不但给出最少枚数，还回溯出一组具体的硬币组合；
自测里另用 BFS（按枚数逐层扩展可达金额）作独立对照。
"""

from __future__ import annotations

from collections import deque


def coin_change(coins: list[int], amount: int) -> int:
    """DP 填表：dp[x] = 凑出 x 的最少硬币数，凑不出返回 -1。

    时间 O(amount * len(coins))，空间 O(amount)。
    """
    if amount < 0:
        return -1
    unreachable = amount + 1  # 比任何可行答案都大的哨兵值
    dp = [unreachable] * (amount + 1)
    dp[0] = 0
    for x in range(1, amount + 1):
        for c in coins:
            if c <= x and dp[x - c] + 1 < dp[x]:
                dp[x] = dp[x - c] + 1
    return dp[amount] if dp[amount] != unreachable else -1


def coin_change_with_plan(coins: list[int], amount: int) -> tuple[int, list[int]]:
    """进阶：返回 (最少枚数, 一组凑法)；凑不出返回 (-1, [])。

    填表时顺带记下每个金额最后用的是哪枚硬币，填完后从 amount
    往回走就能拼出组合。
    """
    if amount < 0:
        return -1, []
    unreachable = amount + 1
    dp = [unreachable] * (amount + 1)
    choice = [-1] * (amount + 1)  # choice[x] = 凑出 x 时最后用的面额
    dp[0] = 0
    for x in range(1, amount + 1):
        for c in coins:
            if c <= x and dp[x - c] + 1 < dp[x]:
                dp[x] = dp[x - c] + 1
                choice[x] = c
    if dp[amount] == unreachable:
        return -1, []
    plan: list[int] = []
    x = amount
    while x > 0:
        c = choice[x]
        plan.append(c)
        x -= c
    return dp[amount], plan


def _brute_coin_change(coins: list[int], amount: int) -> int:
    """独立对照：BFS 按硬币枚数逐层扩展可达金额，先到 amount 的层数即答案。"""
    if amount < 0:
        return -1
    if amount == 0:
        return 0
    seen = {0}
    queue: deque[int] = deque([0])
    used = 0
    while queue:
        used += 1
        for _ in range(len(queue)):
            cur = queue.popleft()
            for c in coins:
                nxt = cur + c
                if nxt == amount:
                    return used
                if nxt < amount and nxt not in seen:
                    seen.add(nxt)
                    queue.append(nxt)
    return -1


if __name__ == "__main__":
    import random

    # 经典例子
    assert coin_change([1, 2, 5], 11) == 3  # 5 + 5 + 1
    assert coin_change([2], 3) == -1
    assert coin_change([1], 0) == 0
    assert coin_change([1, 2, 5], 100) == 20
    assert coin_change([186, 419, 83, 408], 6249) == 20
    count, plan = coin_change_with_plan([1, 2, 5], 11)
    assert count == 3 and sum(plan) == 11 and len(plan) == 3
    assert coin_change_with_plan([2], 3) == (-1, [])

    # 随机对照：小面额集、小金额，与 BFS 独立解比对；
    # 进阶版给出的组合要真的能凑出金额且枚数最优
    rng = random.Random(20261221)
    for _ in range(300):
        coins = sorted(rng.sample(range(1, 20), rng.randint(1, 5)))
        amount = rng.randint(0, 60)
        expected = _brute_coin_change(coins, amount)
        assert coin_change(coins, amount) == expected, (coins, amount)
        count, plan = coin_change_with_plan(coins, amount)
        assert count == expected, (coins, amount)
        if expected >= 0:
            assert sum(plan) == amount and len(plan) == count, (coins, amount, plan)
            assert all(c in coins for c in plan), (coins, amount, plan)
        else:
            assert plan == [], (coins, amount, plan)
    print("SELFTEST_OK")
