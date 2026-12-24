# app.py — 设备运维看板 v1
import streamlit as st
from src.parser import parse_fault_excel

st.set_page_config(page_title="设备运维看板", page_icon="🔧", layout="wide")
st.title("🔧 设备运维看板")

# 读数据
records = parse_fault_excel("data/raw/fault_records.xlsx")

if not records:
    st.warning("没解析到数据，检查台账路径和表头")
else:
    # 顶部统计卡片
    col1, col2, col3 = st.columns(3)
    col1.metric("总故障", len(records))
    col2.metric("未解决", sum(1 for r in records if not r.resolved))
    avg = sum(r.duration_hours for r in records) / len(records)
    col3.metric("平均维修时长", f"{avg:.1f}h")

    st.divider()

    # 筛选
    devices = ["全部"] + sorted({r.device_model for r in records if r.device_model})
    device = st.selectbox("按设备筛选", devices)
    show_only_open = st.checkbox("只看未解决")

    filtered = records
    if device != "全部":
        filtered = [r for r in filtered if r.device_model == device]
    if show_only_open:
        filtered = [r for r in filtered if not r.resolved]

    st.subheader(f"故障列表（{len(filtered)}条）")
    for r in filtered:
        status = "✅已解决" if r.resolved else "❌未解决"
        with st.expander(f"{r.device_model} | {r.fault_time:%Y-%m-%d} | {status}"):
            st.write(f"**描述**:{r.description}")
            st.write(f"**维修人**:{r.repair_person or '—'}")
            st.write(f"**时长**:{r.duration_hours}h")
