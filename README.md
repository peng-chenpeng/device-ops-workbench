# 设备运维工作台（device-ops-workbench）

解析设备故障台账（Excel），转为结构化数据，便于统计与分析

## 功能

-读取 Excel 维修台账
-兼容多种日期格式（字符串 / datetime / Excel序列号）
-解析为 Python 对象（dataclass）
-运行日志留痕（logs/app.log）

## 项目结构