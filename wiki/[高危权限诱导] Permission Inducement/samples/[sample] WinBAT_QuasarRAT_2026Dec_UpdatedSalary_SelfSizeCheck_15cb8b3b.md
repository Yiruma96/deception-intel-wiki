---
title: "[sample] WinBAT_QuasarRAT_2026Dec_UpdatedSalary_SelfSizeCheck_15cb8b3b（2026-12-05 QuasarRAT假薪资调整批处理UPDATED_SALARY_202627.bat：521KB自校验文件体积反篡改+伪CI/CD发布头+Base64/certutil加载）"
category: 高危权限诱导
platform: Windows/BAT
family: QuasarRAT
sha256: 15cb8b3b7ea79e8c08cff144b8aca6a3be387e267c177de439e85c8b67af2f8b
archive_sha256: a008dd5539c5ca64f85526201f09a1f57baa3f7aa44f2b814cfb2c8be313e341
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\15cb8b3b7ea79e8c\15cb8b3b7ea79e8c08cff144b8aca6a3be387e267c177de439e85c8b67af2f8b.bat"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\15cb8b3b7ea79e8c08cff144b8aca6a3be387e267c177de439e85c8b67af2f8b.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - windows_batch_hr_salary_lure
  - windows_lolbin_certutil_powershell
coercion_mechanisms:
  - hr_updated_salary_2026_2027_table_lure
evasion_techniques:
  - self_file_size_anti_tamper_check_521663
  - fake_cicd_deploy_id_release_channel_header
  - 521kb_embedded_base64_payload_bat
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] AsyncRAT滥用TryCloudflare临时隧道与假税务发票远控窃密.md"
analyzed_at: 2026-12-07
wave: overnight-wave-33
---

# [sample] WinBAT_QuasarRAT_2026Dec_UpdatedSalary_SelfSizeCheck_15cb8b3b（2026-12-05 QuasarRAT假薪资调整批处理UPDATED_SALARY_202627.bat：521KB自校验文件体积反篡改+伪CI/CD发布头+Base64/certutil加载）

> **一句话画像**：**2026-12-05** 最新捕获的企业人事主题 `QuasarRAT` 实样 **`UPDATED_SALARY_202627.bat`**（521.7 KB）：利用年末调薪热点诱骗员工双击，首行植入 **`if not "%~z0"=="521663" exit /b`** 精确自校验自身字节数以对抗自动化沙箱插桩或分析师修改注释，并伪造 `rem Deploy ID: ... | Stage: Release | Channel: Stable` 合法发布脚本头部掩护内嵌 `certutil` / `FromBase64String` 远控载荷。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `15cb8b3b7ea79e8c08cff144b8aca6a3be387e267c177de439e85c8b67af2f8b` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Windows/BAT` / `QuasarRAT` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `UPDATED_SALARY_202627.bat` / `2026-12-05` / `521,663` 字节 |
| 文件形态 / 静态特征命中 | `bat` / `certutil, frombase64string, iex` |
| 本地解包实体路径 | [15cb8b3b7ea79e8c08cff144b8aca6a3be387e267c177de439e85c8b67af2f8b.bat](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/15cb8b3b7ea79e8c/15cb8b3b7ea79e8c08cff144b8aca6a3be387e267c177de439e85c8b67af2f8b.bat) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\15cb8b3b7ea79e8c\15cb8b3b7ea79e8c08cff144b8aca6a3be387e267c177de439e85c8b67af2f8b.bat`) |
| 本地加密归档包（密码 `infected`） | [15cb8b3b7ea79e8c08cff144b8aca6a3be387e267c177de439e85c8b67af2f8b.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/15cb8b3b7ea79e8c08cff144b8aca6a3be387e267c177de439e85c8b67af2f8b.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\15cb8b3b7ea79e8c08cff144b8aca6a3be387e267c177de439e85c8b67af2f8b.zip`) |
| 挂载主事件档案 | [[[事件] AsyncRAT滥用TryCloudflare临时隧道与假税务发票远控窃密]] |

## 2. 实际攻击手法与静态逆向实证

- **精确字节级自校验反调试（`%~z0==521663`）**：一旦动态沙箱在批处理开头插入日志指令或换行，文件大小即刻变化导致脚本静默 `exit /b` 退出，暴露出 2026 年底脚本类木马面向自动化分析流水线的精细对抗。
- **年末薪资敏感主题 + 伪工程发布头**：精准命中企业办公场景高频社会工程钩子。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_batch_hr_salary_lure, windows_lolbin_certutil_powershell`
  - 诱导/胁迫机制：`hr_updated_salary_2026_2027_table_lure`
  - 规避与对抗特征：`self_file_size_anti_tamper_check_521663, fake_cicd_deploy_id_release_channel_header, 521kb_embedded_base64_payload_bat`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接检出“HR 薪资类文件名却为 521 KB 超大 `.bat` + `%~z0` 自大小反篡改校验 + `certutil`/`FromBase64String`”。
  - **HSDR（高敏行为识别）**：拦截 `cmd.exe` 执行邮件/下载目录批处理并派生编码内存载荷落地 `QuasarRAT`。
  - **3B-Agent**：针对企图以可执行脚本形式打开“2026-27 调薪表”的场景立即预警。
