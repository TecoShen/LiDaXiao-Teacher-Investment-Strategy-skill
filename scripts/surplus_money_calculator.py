def calculate_surplus_money(
    monthly_rigid_expense: float,
    emergency_fund_months: int = 6,
    future_3y_expense: float = 0,
    total_family_assets: float = 0,
    long_term_fund_ratio: float = 1.0
) -> dict:
    """
    计算符合李大霄标准的可投入股票的余钱额度
    :param monthly_rigid_expense: 家庭月度刚性支出（元）
    :param emergency_fund_months: 应急备用金月数（6-12个月）
    :param future_3y_expense: 未来3年确定性支出总额（元）
    :param total_family_assets: 家庭总资产（元）
    :param long_term_fund_ratio: 剩余资金中30年以上无使用计划的比例（0-1）
    :return: 计算结果字典
    """
    # 步骤1：计算应急备用金
    emergency_fund = monthly_rigid_expense * emergency_fund_months
    
    # 步骤2：计算扣除应急和中期支出后的剩余资金
    available_fund = total_family_assets - emergency_fund - future_3y_expense
    if available_fund < 0:
        available_fund = 0
    
    # 步骤3：计算30年以上无使用计划的资金
    long_term_fund = available_fund * long_term_fund_ratio
    
    # 步骤4：应用家庭总资产20%红线
    max_allowed = total_family_assets * 0.2
    final_stock_fund = min(long_term_fund, max_allowed)
    
    return {
        "应急备用金": round(emergency_fund, 2),
        "扣除中期支出后剩余资金": round(available_fund, 2),
        "30年以上无使用计划资金": round(long_term_fund, 2),
        "家庭总资产20%红线": round(max_allowed, 2),
        "最终可投入股票的资金上限": round(final_stock_fund, 2),
        "合规性判断": "符合余钱投资标准" if final_stock_fund > 0 else "暂无符合标准的可投资金"
    }

if __name__ == "__main__":
    # 示例使用
    result = calculate_surplus_money(
        monthly_rigid_expense=10000,
        emergency_fund_months=12,
        future_3y_expense=300000,
        total_family_assets=2000000,
        long_term_fund_ratio=0.8
    )
    for k, v in result.items():
        print(f"{k}: {v}")