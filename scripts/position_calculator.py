def calculate_position(
    market_pe_percentile: float,
    index_point: float,
    daily_turnover: float = 0
) -> dict:
    """
    计算符合李大霄标准的建议仓位
    :param market_pe_percentile: 全市场PE历史分位（0-100）
    :param index_point: 当前上证指数点位
    :param daily_turnover: 全市场单日成交额（亿元）
    :return: 仓位建议字典
    """
    # 基础仓位判断
    if index_point < 3000:
        base_position = 70
    elif 3000 <= index_point < 3400:
        base_position = 60
    elif 3400 <= index_point < 4000:
        base_position = 50
    else:
        base_position = 30
    
    # 估值分位调整
    if market_pe_percentile < 10:
        adjusted_position = min(base_position + 10, 70)
    elif 10 <= market_pe_percentile < 30:
        adjusted_position = base_position
    elif 30 <= market_pe_percentile < 80:
        adjusted_position = base_position - 10
    else:
        adjusted_position = min(base_position - 20, 30)
    
    # 成交额泡沫调整
    if daily_turnover > 30000:
        adjusted_position = min(adjusted_position, 30)
        bubble_warning = "触发泡沫化降仓信号，仓位强制降至30%以下"
    else:
        bubble_warning = "未触发泡沫化降仓信号"
    
    return {
        "当前指数点位": index_point,
        "全市场PE历史分位": f"{market_pe_percentile}%",
        "单日成交额": f"{daily_turnover}亿元",
        "基础建议仓位": f"{base_position}%",
        "估值调整后仓位": f"{adjusted_position}%",
        "泡沫预警": bubble_warning,
        "重要提示": "以上仓位不得突破家庭总资产20%的绝对红线"
    }

if __name__ == "__main__":
    # 示例使用
    result = calculate_position(
        market_pe_percentile=25,
        index_point=3200,
        daily_turnover=12000
    )
    for k, v in result.items():
        print(f"{k}: {v}")