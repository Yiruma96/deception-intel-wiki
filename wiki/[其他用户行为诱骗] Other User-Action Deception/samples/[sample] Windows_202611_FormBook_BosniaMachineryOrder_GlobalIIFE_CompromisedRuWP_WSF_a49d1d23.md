---
type: sample-analysis
title: "Windows 2026-11 FormBook 波黑机械采购单 Bosna hersek Siparis Makine.wsf（(function(global){'use strict'}) 洁净闭包 + 失陷俄站 WordPress wp-includes 拉取 4KMK4.ps1 实样）"
track: 其他用户行为诱骗
platform: Windows
family: "FormBook-CleanIIFE-WSF"
sha256: a49d1d23b34d9ad0c2bf04dd871fd6219c48810ef1cd70740badc1f769226796
sample_date: "2026-11-23"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a49d1d23b34d9ad0/a49d1d23b34d9ad0c2bf04dd871fd6219c48810ef1cd70740badc1f769226796.wsf"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/a49d1d23b34d9ad0c2bf04dd871fd6219c48810ef1cd70740badc1f769226796.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-WSF-Script-Dropper", "Compromised-WordPress-Payload-Hosting"]
coercion_mechanisms: ["b2b-machinery-order-lure-unverified"]
evasion_techniques: ["clean-strict-iife-low-entropy", "compromised-wordpress-wp-includes-hosting", "wsf-xml-cdata-wrapper"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-11 FormBook 波黑机械采购单 Bosna hersek Siparis Makine.wsf（(function(global){'use strict'}) 洁净闭包 + 失陷俄站 WordPress wp-includes 拉取 4KMK4.ps1 实样）

> 归属主线：`密码框诱导` | 平台：`Windows` | 家族：`FormBook-CleanIIFE-WSF` | 关联事件页：[[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `a49d1d23b34d9ad0c2bf04dd871fd6219c48810ef1cd70740badc1f769226796` |
| **归档 SHA-256（MalwareBazaar）** | `a49d1d23b34d9ad0c2bf04dd871fd6219c48810ef1cd70740badc1f769226796` |
| **原始样本名 / 格式 / 体积** | `Bosna hersek Siparis Makine ve Aksamları-34525 Talep .wsf` / `wsf` / `5,443` bytes |
| **捕获时间 / 家族标签** | `2026-11-23` / `Formbook` |
| **本地解压样本路径（永久留存）** | [a49d1d23b34d9ad0c2bf04dd871fd6219c48810ef1cd70740badc1f769226796.wsf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a49d1d23b34d9ad0/a49d1d23b34d9ad0c2bf04dd871fd6219c48810ef1cd70740badc1f769226796.wsf) |
| **本地原始加密归档（永久留存）** | [a49d1d23b34d9ad0c2bf04dd871fd6219c48810ef1cd70740badc1f769226796.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a49d1d23b34d9ad0c2bf04dd871fd6219c48810ef1cd70740badc1f769226796.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-11-23 捕获的 **`FormBook` 巴尔干/土耳其跨境机械订单钓鱼脚本 `Bosna hersek Siparis Makine ve A...wsf`**（5,443 字节）。脚本与次日 `c3a4cac3` 形成连续两日多态演进对比：同样采用洁净低熵 `(function (global) { 'use strict'; ... })` 现代 JS 模块风格包裹在 XML `.wsf` `<job>` 中，将二阶段 PowerShell 载荷 **`4KMK4.ps1`** 寄生在被入侵俄罗斯 WordPress 网站核心目录 **`hxxps://dbulyakov[.]ru/wp-includes/Text/1zquynx/atrxgsh/gufzwrv/4KMK4[.]ps1`** 下以借助正常域名逃避网关封堵。

### 实测字节级取证证据
- 洁净 `.wsf` IIFE + 失陷 WordPress 核心目录铁证：`<?xml version='1.0'?><job><script language='JScript'><![CDATA[(function (global) { 'use strict'...` 指向 `hxxps://dbulyakov[.]ru/wp-includes/Text/1zquynx/atrxgsh/gufzwrv/4KMK4[.]ps1`（5,443 字节）。

## 3. 端到端诱骗与执行链条

发送波黑机械设备采购单 `.wsf` -> `wscript.exe` 无混淆访问失陷 WordPress 核心目录拉取 `4KMK4.ps1` -> 落地并注入 `FormBook` 窃取外贸企业浏览器与邮件凭据。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 `.wsf` 脚本连接陌生域名 `/wp-includes/` 下载 `.ps1` 并结合 `WScript.Shell` 执行 100% 静态判黑；`HSDR` 阻断 `wscript.exe` 外连并派生隐藏 PowerShell。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — WSF 为明文 XML + JScript CDATA 结构，URL、落地目录与 ActiveX COM 调用均可直接静态抽取，SG 层证据充分。
- **落盘二进制精确校验**：`SHA-256 = a49d1d23b34d9ad0c2bf04dd871fd6219c48810ef1cd70740badc1f769226796` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a49d1d23b34d9ad0/a49d1d23b34d9ad0c2bf04dd871fd6219c48810ef1cd70740badc1f769226796.wsf)

**实证复核摘要**：该 WSF 为一份结构整洁、无混淆的 JScript 下载器，明文硬编码从失陷 WordPress 站点 `wp-includes` 深层路径拉取 `4KMK4[.]ps1` 并落地至 `C:\Temp\`，属于典型的低熵反启发式脚本投放。本地字节中不存在任何假密码弹窗、网页登录框或凭据窃取实现，`has_pwd_input` 为 false。因此应按静默窃密投递脚本子轨重分类，原报告中的浏览器/邮箱凭据窃取能力超出本样本可证范围。

**本地磁盘实测证据锚点**：
- 落盘 5,443 字节，SHA-256 与 `a49d1d23b34d9ad0c2bf04dd871fd6219c48810ef1cd70740badc1f769226796` 一致，magic 为 `3c3f786d6c207665`（即 `<?xml ve`），确为 WSF 脚本。
- 配置对象明文硬编码 `address: 'hxxps://dbulyakov[.]ru/wp-includes/Text/1zquynx/atrxgsh/gufzwrv/4KMK4[.]ps1'`、`directory: 'C:\\Temp\\'`、`maxAttempts: 2`，指向失陷 WordPress 站点 `wp-includes` 路径下的 PowerShell 载荷。
- 全文为 ES3 兼容的干净 IIFE 闭包（`(function (global) { 'use strict'; ... })(this)`），`has_pwd_input` 为 false，无任何 UI/表单组件。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 的 `Windows-Browser-Mail-Credential-Theft` 断言在本地字节中无对应实现，脚本仅负责下载 `.ps1`，凭据窃取能力不可由该样本静态证实。
- 原 MD 声称的波黑/土耳其机械采购单原始文件名与诱饵文案未出现在 ground_truth 的 `file_name` 或文本片段中，诱饵话术无法核验。
- 原 MD 归入 `密码框诱导`，但 `has_pwd_input` 为 false，全文无登录框/假密码弹窗/覆盖层等 UI 诱导代码，归属需修正。
<!-- CLAUDE_AUDIT_END -->
