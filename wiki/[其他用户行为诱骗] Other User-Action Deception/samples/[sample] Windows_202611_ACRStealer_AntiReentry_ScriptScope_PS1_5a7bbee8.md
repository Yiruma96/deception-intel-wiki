---
title: "Windows 2026-11 ACRStealer 防重入作用域守护 PowerShell 窃密加载器实样"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "ACRStealer-PS1"
sha256: 5a7bbee80279f2fb0f509eff126c7672ccb42ff151bbff89fe3030c5eb43c536
first_seen: "2026-11-09"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\5a7bbee80279f2fb\\5a7bbee80279f2fb0f509eff126c7672ccb42ff151bbff89fe3030c5eb43c536.ps1"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\5a7bbee80279f2fb0f509eff126c7672ccb42ff151bbff89fe3030c5eb43c536.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-PowerShell-Obfuscated-Loader", "Script-Based-Payload-Delivery"]
coercion_mechanisms: ["unverified-lure-script-execution"]
evasion_techniques: ["script-scope-anti-reentry-guard", "pscallstack-depth-anti-analysis", "xor-dynamic-control-variable"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-11 ACRStealer 防重入作用域守护 PowerShell 窃密加载器实样

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `5a7bbee80279f2fb0f509eff126c7672ccb42ff151bbff89fe3030c5eb43c536` |
| **归档 SHA-256（MalwareBazaar）** | `5a7bbee80279f2fb0f509eff126c7672ccb42ff151bbff89fe3030c5eb43c536` |
| **原始文件名 / 类型** | `sample2.ps1` / `ps1`（`2,019,260` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `ACRStealer-PS1` |
| **首次捕获日期 / 情报标签** | `2026-11-09` / `ACRStealer, ps1` |
| **本地解包实样路径** | [5a7bbee80279f2fb0f509eff126c7672ccb42ff151bbff89fe3030c5eb43c536.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/5a7bbee80279f2fb/5a7bbee80279f2fb0f509eff126c7672ccb42ff151bbff89fe3030c5eb43c536.ps1) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5a7bbee80279f2fb\5a7bbee80279f2fb0f509eff126c7672ccb42ff151bbff89fe3030c5eb43c536.ps1`) |
| **本地原始加密归档路径** | [5a7bbee80279f2fb0f509eff126c7672ccb42ff151bbff89fe3030c5eb43c536.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/5a7bbee80279f2fb0f509eff126c7672ccb42ff151bbff89fe3030c5eb43c536.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\5a7bbee80279f2fb0f509eff126c7672ccb42ff151bbff89fe3030c5eb43c536.zip`) |
| **挂载父页面** | [[[事件] ACR Stealer 滥用Steam社区DDR C2与CVE-2024-21412窃密木马]] |

## 2. 实样深度逆向摘要

2026-11-09 实时捕获的 **`ACRStealer` PowerShell 加载器实样**（`sample2.ps1`）。脚本采用 `$script:x4d749d84 = 820058` 与 **`Get-Variable -Name _oMxfUCf -Scope Script -ErrorAction SilentlyContinue`** 构造防重入互斥状态机控制流，规避部分静态/动态模拟执行器重复遍历，最终在内存中释放 `ACRStealer`（以滥用 Steam 社区/Google Docs 动态死信箱 C2 著称）窃取浏览器与加密货币凭据。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`ps1` / `2,019,260` 字节
- 作用域防重入控制流混淆：脚本入口即通过 `Get-Variable -Scope Script` 检测标记位并结合大整数状态值驱动解密分支。
- 与已收录 `ACR Stealer` 死信箱 C2 事件脉络直接对应，补齐该家族 2026-11 真实在野 PowerShell 载体。

## 4. 真实诱导与攻击链还原

由钓鱼脚本或 ClickFix 剪贴板触发执行 `.ps1` -> 通过 `$script:` 状态机解码内存载荷 -> 依托动态死信箱解析最新 C2 -> 窃取浏览器密码、Session Cookie 与加密钱包。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对高混淆 `$script:` 十六进制变量名 + 状态机解密框架静态标黑；`HSDR` 在 PowerShell 反射加载内存程序集并读取浏览器凭据库时立即阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 该样本为 2 MB 纯文本 PowerShell 脚本，字节可读，静态可提取脚本作用域守卫、异或常量等结构特征，故保留 SG 静态层。
- **落盘二进制精确校验**：`SHA-256 = 5a7bbee80279f2fb0f509eff126c7672ccb42ff151bbff89fe3030c5eb43c536` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5a7bbee80279f2fb/5a7bbee80279f2fb0f509eff126c7672ccb42ff151bbff89fe3030c5eb43c536.ps1)

**实证复核摘要**：该样本为 2,019,260 字节高度混淆的 PowerShell 脚本：头部利用 Get-Variable -Scope Script 与 Get-PSCallStack 深度计数构建防重入/反沙箱守卫，并以位异或动态改写控制变量、调用随机命名函数；尾部填充大量等价算术恒等式与异或噪声。实测无 URL、无密码输入框，无任何仿冒登录界面，符合后台窃密加载器的无 UI 投递特征。ACRStealer 家族归属、Steam 社区 C2 与 CVE-2024-21412 利用链均无法由头尾字节证实，静态仅能确认其混淆与反分析骨架。

**本地磁盘实测证据锚点**：
- 磁盘实样为 2,019,260 字节 PS1（SHA-256 5a7bbee8…3c536），头部以 Get-Variable -Scope Script 配合 Get-PSCallStack 调用栈计数实现防重入/反沙箱守卫。
- 头部控制变量 $script:x4d749d84 经 -bxor 342、-bxor 2352 等位异或动态改写，并调用随机命名函数如 xHZ4mxBUn 260 497 555，属典型混淆骨架。
- 尾部由 (40936472L + 16435L - 16435L + …) 等价恒等式与 -bxor 数字噪声填充；ground_truth 记录 urls 为空、无密码输入框。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 称该样本滥用 Steam 社区 DDR C2 并利用 CVE-2024-21412，但 ground_truth 中 urls 为空，头尾片段未见 Steam/DDR/C2 域名或 CVE 相关字符串，相关链条无法由实测字节验证。
- family 字段的 ACRStealer-PS1 归属仅来自源池标签，实测头部片段只呈现通用 PowerShell 防重入混淆骨架，缺少可据以定族的家族指纹。
- 原 MD 的 coercion_mechanisms 写为 clickfix-or-lure-script-execution，但实测脚本内无任何诱导文本或剪贴板载荷，ClickFix 要素不可证实。
<!-- CLAUDE_AUDIT_END -->
