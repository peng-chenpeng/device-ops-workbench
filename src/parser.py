from openpyxl import load_workbook
from datetime import datetime, timedelta
from .models import FaultRecord
from .logger import logger

def parse_fault_excel(file_path):
    records = []
    wb = load_workbook(file_path, data_only=True)
    ws = wb.active
    for row in ws.iter_rows(min_row=2, values_only=True):
        if not any(row):
            continue
        try:
            dm = str(row[0]).strip() if row[0] else ""
            ft = row[1]
            desc = str(row[2]).strip() if row[2] else ""
            rp = str(row[3]).strip() if row[3] else ""
            dur = float(row[4]) if row[4] else 0.0
            res = str(row[5]).strip() in ("是","yes","Y","y")
            if isinstance(ft, str):
                try:
                    ft = datetime.strptime(ft.strip(), "%Y-%m-%d %H:%M:%S")
                except ValueError:
                    ft = datetime.strptime(ft.strip(), "%Y/%m/%d %H:%M")
            elif isinstance(ft, datetime):
                pass
            else:
                ft = datetime(1899,12,30) + timedelta(days=float(ft))
            records.append(FaultRecord(dm, ft, desc, rp, dur, res))
            logger.info(f"OK: {dm}")
        except Exception as e:
            logger.error(f"FAIL: {row} {e}")
    logger.info(f"total: {len(records)}")
    return records
