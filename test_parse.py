from src.parser import parse_fault_excel
records = parse_fault_excel("data/raw/fault_records.xlsx")
print(f"\n共解析 {len(records)} 条记录\n")
for i, r in enumerate(records, 1):
    print(f"【第{i}条】")
    print(f"  设备: {r.device_model}")
    print(f"  时间: {r.fault_time}")
    print(f"  描述: {r.description}")
    print(f"  人员: {r.repair_person}")
    print(f"  时长: {r.duration_hours} 小时")
    print(f"  解决: {'是' if r.resolved else '否'}")
    print()
