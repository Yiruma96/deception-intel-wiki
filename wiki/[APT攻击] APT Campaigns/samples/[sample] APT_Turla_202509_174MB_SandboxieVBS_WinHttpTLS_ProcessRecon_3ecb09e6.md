---
title: "俄 FSB Turla APT 2025-09 1.74MB 侦察脚本 Sandboxie.vbs（进程枚举 + WinHttp 忽略 TLS 校验外传实样）"
type: sample_analysis
track: APT攻击
platform: Windows
family: "Turla (Secret Blizzard)"
sha256: 3ecb09e659bcb500f9f40d022579a09acb11aec3a92c03e7d3fd2e56982d9eea
first_seen: "2025-09-29"
source_pool: live_malwarebazaar
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Turla Secret Blizzard ApolloShadow 运营商中间人劫持安装伪造根证书.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\3ecb09e659bcb500\\3ecb09e659bcb500f9f40d022579a09acb11aec3a92c03e7d3fd2e56982d9eea.vbs"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\3ecb09e659bcb500f9f40d022579a09acb11aec3a92c03e7d3fd2e56982d9eea.zip"
attack_surface: ["Windows VBS script", "WinHttp C2 exfil"]
coercion_mechanisms: ["security-tool masquerade"]
evasion_techniques: ["WinHttp TLS-validation-ignore", "XOR blob obfuscation"]
solvable_layers: ["SG", "3B-Agent"]
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Turla Secret Blizzard ApolloShadow 运营商中间人劫持安装伪造根证书.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# 俄 FSB Turla APT 2025-09 1.74MB 侦察脚本 Sandboxie.vbs（进程枚举 + WinHttp 忽略 TLS 校验外传实样）

> **实测定位**：Wave 41 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `3ecb09e659bcb500f9f40d022579a09acb11aec3a92c03e7d3fd2e56982d9eea` |
| **原始交付文件名 / 归档** | `Sandboxie.vbs` |
| **归属家族 / 赛道** | `Turla (Secret Blizzard)` / **APT攻击**（`Windows`） |
| **首次捕获 / 归档日期** | `2025-09-29`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `1,742,813` 字节 |
| **本地落盘路径（永久留存）** | [3ecb09e659bcb500f9f40d022579a09acb11aec3a92c03e7d3fd2e56982d9eea.vbs](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/3ecb09e659bcb500/3ecb09e659bcb500f9f40d022579a09acb11aec3a92c03e7d3fd2e56982d9eea.vbs) |
| **本地归档路径** | [3ecb09e659bcb500f9f40d022579a09acb11aec3a92c03e7d3fd2e56982d9eea.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/3ecb09e659bcb500f9f40d022579a09acb11aec3a92c03e7d3fd2e56982d9eea.zip) |
| **父级事件档案** | [[[APT] Turla Secret Blizzard ApolloShadow 运营商中间人劫持安装伪造根证书]] |

## 2. 核心发现摘要

2025-09-29 捕获的俄罗斯 FSB 顶级 APT 组织 **`Turla`（Secret Blizzard）** 1.74 MB 巨型 VBS 侦察与载荷投递脚本 `Sandboxie.vbs`（`3ecb09e6`）。样本伪装成安全隔离工具 `Sandboxie`，以 1.74 MB 重度混淆函数与无意义长命名包裹核心侦察逻辑：遍历本机全量运行进程（`Process.Name & vbCRLF`，用于识别终端 EDR/沙箱环境），实例化 **`WinHttp.WinHttpRequest.5.1`** 并显式设置 **`Option(4) = 13056`**（忽略全部自签名/过期/域名不匹配 TLS 证书错误）以纯文本 POST 外传进程列表，同时内置 `rundll32` 与 `curl` 拉取二阶段后门。

## 3. 逆向与静态结构实证

- WinHttp 强制忽略全量 TLS 校验：`Set objHTTP = CreateObject("WinHttp.WinHttpRequest.5.1"): objHttp.Option(4) = 13056`（`0x3300` 位掩码屏蔽全部四类 SSL 错误），允许直接对接自签名或中间人劫持基础设施。
- 全量进程清单侦察 + 1.74 MB 体积伪装：先采集全机 `Process.Name` 回传供操作员人工核查是否存在安全软件/分析工具，再结合 `rundll32`/`curl` 下发定制二阶段。

## 4. 完整诱导与攻击链还原

以安全工具名义或横向移动落地 1.74 MB `Sandboxie.vbs` -> 绕过体积截断扫描 -> 枚举全机进程并忽略 TLS 证书校验 POST 至 Turla C2 -> 人工甄别高价值目标后借助 `rundll32`/`curl` 投放核心间谍载荷。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-VBS-APT-Recon-Implant`, `Windows-WinHttp-TLS-Bypass`
- **诱导心理机制**：`security-tool-sandboxie-masquerade`
- **对抗逃逸特征**：`1.74mb-obfuscated-vbs-bloat`, `winhttp-option4-13056-tls-ignore`, `wmi-process-enumeration-exfil`, `rundll32-curl-stage2`
- **分层落地判定**：`SG` 针对 `>500 KB` `.vbs` 同时出现 `WinHttp.WinHttpRequest.5.1` + `Option(4) = 13056` + 进程枚举 + `rundll32`/`curl` 直接标黑；`HSDR` 在 `wscript.exe` 枚举全机安全进程后向自签名 HTTPS 站点 POST 明文列表并拉起 `rundll32` 时阻断；`3B-Agent` 关联 Turla 战术指纹。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, 3B-Agent` — 样本全文可打印（printable_ratio=1.0），并且包含 HtmlFile+XOR 解密、WMI 进程枚举、WinHttp Option(4)=13056 忽略 TLS 校验并 POST 外传等明文行为特征，因此 SG 静态规则能够覆盖。
- **落盘二进制精确校验**：`SHA-256 = 3ecb09e659bcb500f9f40d022579a09acb11aec3a92c03e7d3fd2e56982d9eea` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3ecb09e659bcb500/3ecb09e659bcb500f9f40d022579a09acb11aec3a92c03e7d3fd2e56982d9eea.vbs)

**实证复核摘要**：1.74MB 纯文本 VBS（printable_ratio=1.0），字节级可见 XOR 解密、WMI 主机/进程信息收集与 WinHttp 忽略 TLS 校验的 POST 外传链，与 MD 手法描述吻合；但 urls 为空、C2 运行时拼接，家族归因与上游投递链已超出静态边界。

**本地磁盘实测证据锚点**：
- text_tail 实测：经 WScript.Network 收集计算机名/用户名/域，并用 WMI "Select * from Win32_Process" 枚举进程后拼接；urls 为空，C2 地址由运行时变量 conc 拼接，静态不可见。
- text_head/text_tail 实测：以 CreateObject("HtmlFile") 写入 HTML 文档实现 XOR 解密，尾部 WinHttp.WinHttpRequest.5.1 设 Option(4)=13056 关闭 TLS 校验后 POST 外传。

**自查纠偏记录（较旧版报告修正项）**：
- 文件名标注 174MB，实测 size=1,742,813 字节（约 1.74MB），MD 标题 1.74MB 与实际一致
- Turla/Secret Blizzard 家族归因与 first_seen 2025-09-29 无法由静态字节独立复核
- ui_pwd_hits 含 cvv/bank 但 has_pwd_input=false，未见 UI 密码框，诱骗面仅为 Sandboxie 文件名伪装
<!-- CLAUDE_AUDIT_END -->
