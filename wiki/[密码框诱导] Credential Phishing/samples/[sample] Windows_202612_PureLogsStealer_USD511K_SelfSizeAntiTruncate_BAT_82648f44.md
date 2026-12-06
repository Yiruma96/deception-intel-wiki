---
title: "Windows 2026-12 PureLogsStealer 大额汇款诱饵 USD 511,283.05.bat（if %~z0 lss 1647989 自校验防截断壳实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "PureLogsStealer-AntiTruncate-BAT"
sha256: "82648f44dc02704a97f120757abcdf655c72e49ed268fc077239544da48eaa8c"
first_seen: "2026-12-01"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\82648f44dc02704a\82648f44dc02704a97f120757abcdf655c72e49ed268fc077239544da48eaa8c.bat"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\82648f44dc02704a97f120757abcdf655c72e49ed268fc077239544da48eaa8c.zip"
parent_page: "[事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案.md"
attack_surface: ["Windows-Batch-SelfExtracting-Stealer", "Windows-Browser-Credential-Theft"]
coercion_mechanisms: ["large-511k-usd-wire-payment-curiosity-lure"]
evasion_techniques: ["batch-self-filesize-anti-truncation-guard", "165mb-padded-delayed-expansion-batch"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-12 PureLogsStealer 大额汇款诱饵 USD 511,283.05.bat（if %~z0 lss 1647989 自校验防截断壳实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `82648f44dc02704a97f120757abcdf655c72e49ed268fc077239544da48eaa8c` |
| **归档 SHA-256（MalwareBazaar）** | `82648f44dc02704a97f120757abcdf655c72e49ed268fc077239544da48eaa8c` |
| **原始文件名 / 类型** | `USD 511,283.05.bat` / `bat`（`1,647,989` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `PureLogsStealer-AntiTruncate-BAT` |
| **首次捕获日期 / 情报标签** | `2026-12-01` / `bat, PureLogsStealer` |
| **本地解包实样路径** | [82648f44dc02704a97f120757abcdf655c72e49ed268fc077239544da48eaa8c.bat](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/82648f44dc02704a/82648f44dc02704a97f120757abcdf655c72e49ed268fc077239544da48eaa8c.bat) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\82648f44dc02704a\82648f44dc02704a97f120757abcdf655c72e49ed268fc077239544da48eaa8c.bat`) |
| **本地原始加密归档路径** | [82648f44dc02704a97f120757abcdf655c72e49ed268fc077239544da48eaa8c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/82648f44dc02704a97f120757abcdf655c72e49ed268fc077239544da48eaa8c.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\82648f44dc02704a97f120757abcdf655c72e49ed268fc077239544da48eaa8c.zip`) |
| **挂载父页面** | [[[事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案]] |

## 2. 实样深度逆向摘要

2026-12-01 实时捕获的 1.65 MB 大额金额财务诱饵批处理 **`USD 511,283.05.bat`**（`PureLogsStealer`）。样本在开头第 3 行即植入罕见的 **批处理自检文件大小防截断保护 `if %~z0 lss 1647989 exit /b`**——若安全网关、压缩剥离器或分析脚本为压缩体积而裁剪其 1.65 MB 填充内容，脚本将立刻无害退出以对抗沙箱动态分析；只有保持完整膨胀体积在真实财务人员机器上运行时，才通过 `enabledelayedexpansion` 与十六进制标签状态机 `:v28D89486` 解密释放 `PureLogsStealer` 窃密。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`bat` / `1,647,989` 字节
- 防裁剪反沙箱铁证：`if %~z0 lss 1647989 exit /b` 校验自身精确字节数下限（1.64 MB），精准针对“截断大文本脚本送沙箱”的安全优化策略。
- 精确大额美元命名 `USD 511,283.05.bat` 高度刺激企业财务/外贸人员点击核对。

## 4. 真实诱导与攻击链还原

以 51.1 万美元汇款单邮件附件投递 `.bat` -> 财务人员双击执行 -> 通过 `%~z0` 完整性校验确认未遭截断 -> 解码加载 `PureLogsStealer` 盗取全部浏览器密码、Cookie 与邮件凭据。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对金融金额命名 `.bat` 首行含 `if %~z0 lss <百万级字节> exit /b` 零误报静态判黑；`HSDR` 在 `cmd.exe` 解码拉起窃密载荷读取浏览器数据库时拦截。
