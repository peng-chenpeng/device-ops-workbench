from openpyxl import load_workbook
from datetime import datetime, timedelta
from .models import FaultRecord
from .logger import logger

DATE_FORMATS = ("%Y-%m-%d %H:%M:%S", "%Y/%m/%d %H:%M", "%Y-%m-%d", "%Y/%m/%d")

def _parse_date(v):
    if isinstance(v, datetime):
        return v
    if isinstance(v, str):
        s = v.strip()
        for fmt in DATE_FORMATS:
            try:
                return datetime.strptime(s, fmt)
            except ValueError:
                continue
        logger.warning(f"日期识别失败，兜底今天: {v}")
        return datetime.now()
    if isinstance(v, (int, float)):
        return datetime(1899, 12, 30) + timedelta(days=float(v))
    return datetime.now()

def parse_fault_excel(file_path):
    records = []
    wb = load_workbook(file_path, data_only=True)
    ws = wb.active
    header = [c.value for c in ws[1]]
    col = {name: i for i, name in enumerate(header)}
    logger.info(f"表头: {header}")
    for idx, row in enumerate(ws.iter_rows(min_row=2, values_only=True), start=2):
        if not any(row):
            continue
        try:
            r = FaultRecord(
                device_model=str(row[col.get("设备型号", 0)] or "").strip(),
                fault_time=_parse_date(row[col.get("故障时间", 1)]),
                description=str(row[col.get("故障描述", 2)] or "").strip(),
                repair_person=str(row[col.get("维修人", 3)] or "").strip(),
                duration_hours=float(row[col.get("维修时长(小时)", 4)] or 0),
                resolved=str(row[col.get("是否解决", 5)]).strip() in ("是","yes","Y","y"),
            )
            records.append(r)
        except Exception as e:
            logger.warning(f"第{idx}行跳过: {e} | {row}")
    logger.info(f"解析完成 total={len(records)}")
    return records