def judge_market_cycle(
    industry_capital_net_buy: bool,
    national_team_buy: bool,
    market_pe_percentile: float,
    break_net_rate: float,
    daily_avg_turnover: float,
    policy_support: bool
) -> dict:
    """
    判断A股市场所处的周期阶段
    :param industry_capital_net_buy: 产业资本是否净增持
    :param national_team_buy: 国家队是否增持
    :param market_pe_percentile: 全市场PE历史分位（0-100）
    :param break_net_rate: 全市场破净率（%）
    :param daily_avg_turnover: 市场日均成交额（亿元）
    :param policy_support: 是否有密集救市政策
    :return: 市场周期判断结果
    """
    # 底部信号计数
    bottom_signals = 0
    if industry_capital_net_buy:
        bottom_signals += 1
    if national_team_buy:
        bottom_signals += 1
    if market_pe_percentile < 10:
        bottom_signals += 1
    if break_net_rate >= 15:
        bottom_signals += 1
    if daily_avg_turnover < 8000:
        bottom_signals += 1
    if policy_support:
        bottom_signals += 1
    
    # 顶部信号计数
    top_signals = 0
    if not industry_capital_net_buy:
        top_signals += 1
    if not national_team_buy:
        top_signals += 1
    if market_pe_percentile > 90:
        top_signals += 1
    if daily_avg_turnover > 20000:
        top_signals += 1
    
    # 周期判断
    if bottom_signals >= 5 and market_pe_percentile < 10 and break_net_rate >= 15 and policy_support:
        cycle = "历史大底区间"
        strategy = "按正金字塔原则分批加仓，越跌越买"
    elif bottom_signals >= 3:
        cycle = "底部震荡区间"
        strategy = "逐步建仓，控制仓位在50%以下"
    elif 30 <= market_pe_percentile <= 70:
        cycle = "合理估值区间"
        strategy = "持有为主，核心仓位不动，卫星仓位灵活调整"
    elif top_signals >= 3:
        cycle = "顶部风险区间"
        strategy = "逐步减仓，将仓位降至30%以下"
    else:
        cycle = "震荡整理区间"
        strategy = "保持中性仓位，观望为主"
    
    return {
        "底部信号数量": f"{bottom_signals}/6",
        "顶部信号数量": f"{top_signals}/4",
        "当前市场周期": cycle,
        "对应操作策略": strategy,
        "重要提示": "单一信号不可靠，需多维度共振确认"
    }

if __name__ == "__main__":
    # 示例使用
    result = judge_market_cycle(
        industry_capital_net_buy=True,
        national_team_buy=True,
        market_pe_percentile=8.5,
        break_net_rate=15.8,
        daily_avg_turnover=7200,
        policy_support=True
    )
    for k, v in result.items():
        print(f"{k}: {v}")