---
title: "伊朗 OilRig（APT34）侦察落地脚本 fireeye.vbs（UseDefaultCredentials 穿透企业代理 + googleupdate[.]download 实样）"
type: sample_analysis
track: APT攻击
platform: Windows
family: "OilRig (APT34)"
sha256: 704360d765f6f1ef735594c7ff5fb6c47467dad8abc3133f8e935a6c0c804c8a
first_seen: "2024-02-27"
source_pool: live_malwarebazaar
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] APT34 OilRig招聘宏文档投递SideTwist并滥用Exchange与OneDrive云盘通联.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\704360d765f6f1ef\\704360d765f6f1ef735594c7ff5fb6c47467dad8abc3133f8e935a6c0c804c8a.vbs"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\704360d765f6f1ef735594c7ff5fb6c47467dad8abc3133f8e935a6c0c804c8a.zip"
attack_surface: ["vbs_powershell_downloader", "webclient_proxy_abuse"]
coercion_mechanisms: ["security_vendor_filename_masquerade"]
evasion_techniques: ["googleupdate_domain_masquerade", "ntlm_default_credentials_bypass"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] APT34 OilRig招聘宏文档投递SideTwist并滥用Exchange与OneDrive云盘通联.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# 伊朗 OilRig（APT34）侦察落地脚本 fireeye.vbs（UseDefaultCredentials 穿透企业代理 + googleupdate[.]download 实样）

> **实测定位**：Wave 42 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `704360d765f6f1ef735594c7ff5fb6c47467dad8abc3133f8e935a6c0c804c8a` |
| **原始交付文件名 / 归档** | `fireeye.vbs` |
| **归属家族 / 赛道** | `OilRig (APT34)` / **APT攻击**（`Windows`） |
| **首次捕获 / 归档日期** | `2024-02-27`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `1,883` 字节 |
| **本地落盘路径（永久留存）** | [704360d765f6f1ef735594c7ff5fb6c47467dad8abc3133f8e935a6c0c804c8a.vbs](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/704360d765f6f1ef/704360d765f6f1ef735594c7ff5fb6c47467dad8abc3133f8e935a6c0c804c8a.vbs) |
| **本地归档路径** | [704360d765f6f1ef735594c7ff5fb6c47467dad8abc3133f8e935a6c0c804c8a.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/704360d765f6f1ef735594c7ff5fb6c47467dad8abc3133f8e935a6c0c804c8a.zip) |
| **父级事件档案** | [[[APT] APT34 OilRig招聘宏文档投递SideTwist并滥用Exchange与OneDrive云盘通联]] |

## 2. 核心发现摘要

伊朗情报与安全部（MOIS）关联 **`OilRig`（APT34）** 实样 `fireeye.vbs`（1,883 字节，刻意借安全厂商名 `fireeye` 伪装并落盘于 `%public%\Libraries\`）。脚本针对高防政企内网专门配置 **`$wc.UseDefaultCredentials = $true`**，自动复用当前域用户的 Kerberos/NTLM 凭据透明穿过需要身份认证的企业上网代理，向仿谷歌更新域 **`hxxp://googleupdate[.]download/update-index[.]aspx?req=89330731`** 拉取载荷，并通过 `Replace(DownloadExecute, "-_", "bat")` 将伪扩展名 `.-_` 替换为 `.bat` 执行后再并行拉起 `%public%\Libraries\fireeye.ps1` 建立 DNS/HTTP 后门通道。

## 3. 逆向与静态结构实证

- 穿透企业认证代理铁证：显式配置 `$wc.UseDefaultCredentials=$true` 与 `Microsoft...` User-Agent 复用受害者域账号通过企业代理访问 `hxxp://googleupdate[.]download/update-index[.]aspx?req=89330731`。
- 轻量后缀替换 + 公共目录驻留：采用 `Replace(..., "-_", "bat")` 隐藏 `.bat` 后缀并隐匿于 `%public%\Libraries\`（`dn*.bat` 与 `fireeye.ps1`）。

## 4. 完整诱导与攻击链还原

由前置宏文档或横向渗透落地 `fireeye.vbs` -> 借当前域用户凭据透明穿透企业代理拉取 `googleupdate[.]download` 载荷落盘 `%public%\Libraries\` -> 静默执行批处理与 `fireeye.ps1` 展开长期情报窃取。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-VBS-PowerShell-EnterpriseProxy-Bypass`, `APT-MiddleEast-Espionage`
- **诱导心理机制**：`security-vendor-fireeye-file-masquerade`
- **对抗逃逸特征**：`webclient-usedefaultcredentials-ntlm-proxy`, `googleupdate-download-c2-masquerade`, `string-replace-dash-to-bat-obfuscation`, `public-libraries-staging`
- **分层落地判定**：`SG` 针对 `.vbs` 拼接 `UseDefaultCredentials=$true` + `%public%\Libraries\` + `Replace(..., "-_", "bat")` 直接标黑；`HSDR` 阻断 `wscript.exe` 派生 PowerShell 向 `%public%\Libraries` 落盘 `.bat`/`.ps1` 并外联仿谷歌更新域名。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — VBS 为落地后下载与回传脚本，无 UI 诱饵文本或密码框，SG 无实际判定面。
- **落盘二进制精确校验**：`SHA-256 = 704360d765f6f1ef735594c7ff5fb6c47467dad8abc3133f8e935a6c0c804c8a` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/704360d765f6f1ef/704360d765f6f1ef735594c7ff5fb6c47467dad8abc3133f8e935a6c0c804c8a.vbs)

**实证复核摘要**：1,883 字节 VBS 全文可读，实证其以 WebClient 默认凭据穿透企业代理、从 googleupdate[.]download 拉取载荷并改名 bat 执行、回传 %public%\Libraries 文件；属落地后加载与侦察脚本，不构成 UI 密码框诱骗。

**本地磁盘实测证据锚点**：
- 明文含 UseDefaultCredentials=$true 与 UA 'Microsoft BITS/7.7'，C2 为 hxxp://googleupdate[.]download/update-index[.]aspx?req=89330731。
- 脚本用 Replace(DownloadExecute,'-','bat') 将下载体改名后执行，并将 %public%\Libraries 下文件 Base64 后 UploadFile 回传。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 的 ui_pwd_hits 命中 credential 仅来自 UseDefaultCredentials 字符串且 has_pwd_input=false，并非密码输入界面，不得归入密码框诱导
- MD 将 SG 列入可解决层，但脚本本身无用户诱饵面
<!-- CLAUDE_AUDIT_END -->
