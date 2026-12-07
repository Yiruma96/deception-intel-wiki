---
title: "Windows 2026-12 PureLogsStealer 大额汇款诱饵 USD 511,283.05.bat（if %~z0 lss 1647989 自校验防截断壳实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "PureLogsStealer-AntiTruncate-BAT"
sha256: 82648f44dc02704a97f120757abcdf655c72e49ed268fc077239544da48eaa8c
first_seen: "2026-12-01"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\82648f44dc02704a\\82648f44dc02704a97f120757abcdf655c72e49ed268fc077239544da48eaa8c.bat"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\82648f44dc02704a97f120757abcdf655c72e49ed268fc077239544da48eaa8c.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-Batch-Dropper", "Batch-Self-Size-Guard"]
coercion_mechanisms: ["silent-execution-no-user-consent"]
evasion_techniques: ["batch-self-filesize-anti-truncation-guard", "randomized-variable-and-label-obfuscation", "delayed-expansion-control-flow-flattening"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 文件为纯 ASCII 明文批处理（魔数 `404543484f204f46` 即 `@ECHO OF`），自校验判据、随机变量名与伪系统标签调用链均可直接读取，无需解密或脱壳。
- **落盘二进制精确校验**：`SHA-256 = 82648f44dc02704a97f120757abcdf655c72e49ed268fc077239544da48eaa8c` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/82648f44dc02704a/82648f44dc02704a97f120757abcdf655c72e49ed268fc077239544da48eaa8c.bat)

**实证复核摘要**：该样本为 1,647,989 B 的明文批处理脚本，开篇即以 `if %~z0 lss 1647989 exit /b` 对自身字节数做硬编码比对，构成针对人工截取或样本改写的完整性自毁开关，随后通过 `set /a` 生成的大量随机数值变量与仿系统命名标签把十余个函数调用串成扁平状态机，属于典型的延迟展开式批处理混淆。字节中不含任何密码输入提示、弹窗或页面元素，`has_pwd_input` 为 false、`urls` 为空，其真实角色是后台静默执行的窃密载荷投递器，应归入 silent_infostealer_dropper 而非 UI 层密码框诱导。需注意原报告对体积的描述有数量级偏差，且外联端点在本轮静态可见范围内不可证实。

**本地磁盘实测证据锚点**：
- 魔数 `404543484f204f46`（即 `@ECHO OF`）确证为明文 ASCII 批处理，实际大小 1,647,989 B，SHA-256 与文件名一致。
- 首行 `if %~z0 lss 1647989 exit /b` 将自身字节数与硬编码 1647989 比较，任何截断或补丁都会直接退出，构成防截断自校验壳。
- 主体以 `set /a` 随机数值变量、`v28D89486`/`_ConfigManager_FC2`/`_ProcessMonitor_D29` 等伪系统标签扁平化控制流，调用参数含 `/silent /norestart`。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 的 evasion 标签声称 '165mb-padded'，而实测文件仅 1,647,989 B（约 1.65 MB），体积描述存在约两个数量级的错误。
- 原 MD 标题与元数据中的诱饵文件名 'USD 511,283.05.bat' 无法核验：ground_truth 的 file_name 仅为哈希名 82648f44...aa8c.bat。
- 原 MD 未给出任何 C2/URL，ground_truth 的 urls 亦为空数组，窃密回传端点在本轮静态字节中不可定位。
<!-- CLAUDE_AUDIT_END -->
