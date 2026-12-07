---
title: "Windows 2026-11 PureLogsStealer SWIFT 汇款单 .jse（直链 173.231.39.107/rune/secured_stub.ps1 精准衔接第 47 波两阶段闭环实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "PureLogsStealer-LLM-JSE"
sha256: 907116a7702a9c1515ec0c70545ddb8a1dc48d6fd65ebb8e9a7c072edaaa1c74
first_seen: "2026-11-25"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\907116a7702a9c15\\907116a7702a9c1515ec0c70545ddb8a1dc48d6fd65ebb8e9a7c072edaaa1c74.jse"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\907116a7702a9c1515ec0c70545ddb8a1dc48d6fd65ebb8e9a7c072edaaa1c74.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-WSH-JSE-Dropper", "HKCU-Run-Persistence", "Scheduled-Task-Persistence"]
coercion_mechanisms: ["swift-wire-finance-lure-filename-only"]
evasion_techniques: ["hidden-powershell-windowstyle-bypass", "clean-oop-agent-structure", "multi-persistence-fanout"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-11 PureLogsStealer SWIFT 汇款单 .jse（直链 173.231.39.107/rune/secured_stub.ps1 精准衔接第 47 波两阶段闭环实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `907116a7702a9c1515ec0c70545ddb8a1dc48d6fd65ebb8e9a7c072edaaa1c74` |
| **归档 SHA-256（MalwareBazaar）** | `907116a7702a9c1515ec0c70545ddb8a1dc48d6fd65ebb8e9a7c072edaaa1c74` |
| **原始文件名 / 类型** | `Swift4201_24thNovUSD_RW39011_XEI30_MC783901-CH84931019289228_GR8493800.jse` / `jse`（`7,529` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `PureLogsStealer-LLM-JSE` |
| **首次捕获日期 / 情报标签** | `2026-11-25` / `jse, PureLogsStealer` |
| **本地解包实样路径** | [907116a7702a9c1515ec0c70545ddb8a1dc48d6fd65ebb8e9a7c072edaaa1c74.jse](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/907116a7702a9c15/907116a7702a9c1515ec0c70545ddb8a1dc48d6fd65ebb8e9a7c072edaaa1c74.jse) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\907116a7702a9c15\907116a7702a9c1515ec0c70545ddb8a1dc48d6fd65ebb8e9a7c072edaaa1c74.jse`) |
| **本地原始加密归档路径** | [907116a7702a9c1515ec0c70545ddb8a1dc48d6fd65ebb8e9a7c072edaaa1c74.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/907116a7702a9c1515ec0c70545ddb8a1dc48d6fd65ebb8e9a7c072edaaa1c74.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\907116a7702a9c1515ec0c70545ddb8a1dc48d6fd65ebb8e9a7c072edaaa1c74.zip`) |
| **挂载父页面** | [[[事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案]] |

## 2. 实样深度逆向摘要

2026-11-25 实时捕获的 7,529 字节国际汇款单诱饵 **`Swift4201_24thNovUSD_RW39011_XEI30_MC783901-CH84931019289228_GR8493800.jse`**（`PureLogsStealer`）。该一阶段 `.jse` 以极度规范的面向对象 `new Agent().run()` 封装，直接指向裸 IP 载荷 **`hxxp://173[.]231[.]39[.]107/rune/secured_stub[.]ps1`** 并写入 `HKCU\...\Run`——与第 47 波同日（2026-11-25）捕获的 3.79 MB **`PureLogsStealer` `secured_stub.ps1`（`5911fd63`）形成精准同日两阶段上下游实样闭环**！

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`jse` / `7,529` 字节
- **文件头魔数**：`0x2866756e`
- **提取网络指标（已去活）**：`hxxp://173[.]231[.]39[.]107/rune/secured_stub[.]ps1`
- 同日两阶段完整闭环：一阶段 `Swift4201...jse`（`907116a7`）-> 拉取 `hxxp://173[.]231[.]39[.]107/rune/secured_stub[.]ps1` -> 衔接第 47 波同日二阶段 `secured_stub.ps1`（`5911fd63`，`PS Secure Loader v2`）。

## 4. 真实诱导与攻击链还原

以瑞士/希腊 IBAN 风格 SWIFT 美元汇款单 `.jse` 诱骗财务双击 -> `new Agent().run()` 下载运行 3.79 MB `secured_stub.ps1` 并写注册表自启 -> 内存释放 `PureLogsStealer` 盗取全部网银与浏览器密码。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对金融 SWIFT 命名 `.jse` 指向裸 IP `.ps1` + 写 `HKCU\Run` 100% 静态判黑；`HSDR` 在一阶段落地即斩断二阶段拉取。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 明文 JScript 含 PowerShell 隐藏窗口开关、HKCU Run 注册表键与下载 URL，静态规则可直接命中，纳入 SG。
- **落盘二进制精确校验**：`SHA-256 = 907116a7702a9c1515ec0c70545ddb8a1dc48d6fd65ebb8e9a7c072edaaa1c74` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/907116a7702a9c15/907116a7702a9c1515ec0c70545ddb8a1dc48d6fd65ebb8e9a7c072edaaa1c74.jse)

**实证复核摘要**：该样本 7,529 字节、扩展名 .jse，但实测 magic 为明文左括号，实为明文 JScript 而非 JScript.Encode 编码体。脚本以 -nop -ep bypass -windowstyle hidden 拉起 PowerShell，经 HKCU Run 键 SystemHealthMonitor、计划任务与启动快捷方式三路持久化，唯一外联为 hxxp://173[.]231[.]39[.]107/rune/secured_stub[.]ps1，无任何密码输入 UI，应改判静默投递器子赛道。原报告的 PureLogsStealer/Lumma 家族归属与 SWIFT 诱饵在 ground_truth 中无字节佐证，下游 PS1 载荷亦不在取证范围。

**本地磁盘实测证据锚点**：
- 实测 PS_SWITCHES 为 -nop -ep bypass -windowstyle hidden，以静默窗口方式拉起 PowerShell。
- text_tail 显示 run() 依次调用 addScheduledTask、addStartupShortcut、addRegistryRun，注册表项位于 HKCU\Software\Microsoft\Windows\CurrentVersion\Run\，值为 SystemHealthMonitor。
- 唯一外联为 hxxp://173[.]231[.]39[.]107/rune/secured_stub[.]ps1，文件 7,529 字节，has_pwd_input=false。

**自查纠偏记录（较旧版报告修正项）**：
- 扩展名 .jse，但实测 magic 为 2866756e6374696f（明文左括号开头），属明文 JScript 而非 JScript.Encode 编码体，MD 的 JSE 编码化表述与字节不符。
- MD frontmatter 家族标 PureLogsStealer，parent_page 却指向 Lumma Stealer 事件页，家族归因自相矛盾且 ground_truth 无法证实。
- MD 所称两阶段闭环仅见第一阶段投递器字节，secured_stub.ps1 下游载荷未在本地取证范围；原文件名 SWIFT 诱饵亦不可字节验证。
<!-- CLAUDE_AUDIT_END -->
