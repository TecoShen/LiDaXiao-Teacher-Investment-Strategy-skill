def filter_good_stock(
    roe_5y: list[float],
    dividend_yield: float,
    asset_liability_ratio: float,
    cash_flow_profit_ratio: float,
    is_industry_leader: bool = False
) -> dict:
    """
    筛选符合李大霄标准的好股
    :param roe_5y: 连续5年的ROE数值（%）
    :param dividend_yield: 当前股息率（%）
    :param asset_liability_ratio: 资产负债率（%）
    :param cash_flow_profit_ratio: 经营现金流净额/净利润（%）
    :param is_industry_leader: 是否为行业龙头
    :return: 筛选结果字典
    """
    # 检查ROE条件
    roe_valid = all(roe > 15 for roe in roe_5y) and (max(roe_5y) - min(roe_5y) < 5)
    
    # 检查其他定量条件
    dividend_valid = dividend_yield > 3
    liability_valid = asset_liability_ratio < 50
    cash_flow_valid = cash_flow_profit_ratio > 80
    
    # 综合判断
    all_conditions = [roe_valid, dividend_valid, liability_valid, cash_flow_valid]
    pass_count = sum(all_conditions)
    
    if pass_count == 4:
        result = "完全符合好股定量标准"
        level = "A类优质标的"
    elif pass_count == 3:
        result = "基本符合好股定量标准，需进一步评估定性因素"
        level = "B类待观察标的"
    else:
        result = "不符合好股定量标准，建议规避"
        level = "C类排除标的"
    
    return {
        "ROE连续5年＞15%且波动＜5%": "通过" if roe_valid else "不通过",
        "股息率＞3%": "通过" if dividend_valid else "不通过",
        "资产负债率＜50%": "通过" if liability_valid else "不通过",
        "经营现金流/净利润＞80%": "通过" if cash_flow_valid else "不通过",
        "是否为行业龙头": "是" if is_industry_leader else "否",
        "综合评级": level,
        "筛选结论": result
    }

if __name__ == "__main__":
    # 示例使用
    result = filter_good_stock(
        roe_5y=[16.2, 17.5, 15.8, 18.1, 16.9],
        dividend_yield=4.2,
        asset_liability_ratio=42.5,
        cash_flow_profit_ratio=92,
        is_industry_leader=True
    )
    for k, v in result.items():
        print(f"{k}: {v}")