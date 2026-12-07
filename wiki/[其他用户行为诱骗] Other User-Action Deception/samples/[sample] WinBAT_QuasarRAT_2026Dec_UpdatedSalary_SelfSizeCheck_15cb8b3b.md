---
title: "[sample] WinBAT_QuasarRAT_2026Dec_UpdatedSalary_SelfSizeCheck_15cb8b3b（2026-12-05 QuasarRAT假薪资调整批处理UPDATED_SALARY_202627.bat：521KB自校验文件体积反篡改+伪CI/CD发布头+Base64/certutil加载）"
category: 高危权限诱导
platform: Windows
family: QuasarRAT
sha256: 15cb8b3b7ea79e8c08cff144b8aca6a3be387e267c177de439e85c8b67af2f8b
archive_sha256: a008dd5539c5ca64f85526201f09a1f57baa3f7aa44f2b814cfb2c8be313e341
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\15cb8b3b7ea79e8c\\15cb8b3b7ea79e8c08cff144b8aca6a3be387e267c177de439e85c8b67af2f8b.bat"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\15cb8b3b7ea79e8c08cff144b8aca6a3be387e267c177de439e85c8b67af2f8b.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["windows_batch_loader", "self_size_anti_tamper_check", "embedded_base64_payload"]
coercion_mechanisms: ["fake_ci_cd_deploy_header"]
evasion_techniques: ["self_file_size_anti_tamper_check", "junk_set_a_assignment_padding", "embedded_base64_payload_obfuscation"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-33
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 该 BAT 头部为明文脚本，自体积校验、伪 CI/CD 发布头、混淆 set 指令与编码载荷块均可静态提取特征，并非全加密无明文二进制，因此 SG 静态层成立；但尾部 base64 载荷未解码，其第二层行为不可静态验证。
- **落盘二进制精确校验**：`SHA-256 = 15cb8b3b7ea79e8c08cff144b8aca6a3be387e267c177de439e85c8b67af2f8b` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/15cb8b3b7ea79e8c/15cb8b3b7ea79e8c08cff144b8aca6a3be387e267c177de439e85c8b67af2f8b.bat)

**实证复核摘要**：该样本为 521,663 字节 Windows 批处理文件（SHA-256 15cb8b3b…，魔数 @echo Of），首行以 if not "%~z0"=="521663" exit /b 精确比对自身体积，属对抗沙箱插桩与人工修改的自校验反分析手法；头部混入大量 set /a 伪赋值、if exist nul 死代码与伪 CI/CD 发布元数据（Deploy ID/Stage/Channel/Timestamp），尾部为重复 base64 字符流构成的不透明编码载荷。ground_truth 未提供解码后明文、URL 或 C2 配置，故载荷真实行为、家族归因（原 MD 声称 QuasarRAT）与诱饵主题均无法静态复核，静态结论仅能确认其为“自校验+混淆+内嵌编码载荷”的批处理加载器形态，更深的网络行为与家族归属处于本次分析的行为不可知边界。

**本地磁盘实测证据锚点**：
- 实测 SHA-256 为 15cb8b3b7ea79e8c08cff144b8aca6a3be387e267c177de439e85c8b67af2f8b，体积 521,663 字节，魔数 406563686f204f66（即 @echo Of）确认为 ASCII 批处理脚本。
- text_head 首行含 if not "%~z0"=="521663" exit /b，与实测体积 521663 精确一致，构成自体积反篡改校验。
- text_head 含伪 CI/CD 发布头 rem Deploy ID: 060b7b70-75b8-471f-99fe-5128ea4c28c9 / Stage: Release / Channel: Stable / Timestamp: 2026-11-29 13:50:22 UTC，并夹杂大量 set /a 伪赋值与 if exist nul 死代码；text_tail 为重复 base64 字符流，urls 为空、has_pwd_input=false。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 将家族归因定为 QuasarRAT，但 ground_truth 未提供解码后的载荷、URL 或配置提取，家族归因无法在字节层复核。
- 原 MD 声称 certutil/FromBase64String 远程加载链，ground_truth 的 text_head 仅见 certutil -hashfile "%ComSpec%" MD5（自哈希），未见 -decode/-urlcache 下载或 FromBase64String 解密指令。
- 原 MD 声称原始文件名 UPDATED_SALARY_202627.bat 及 HR 调薪诱饵主题，但磁盘实体为哈希命名的 .bat，text_head 中不存在 salary/HR 字样，诱饵主题不可字节验证。
- ground_truth 的 urls 为空，原报告未给出任何可在实测字节中核对的 C2/下载地址。
<!-- CLAUDE_AUDIT_END -->
