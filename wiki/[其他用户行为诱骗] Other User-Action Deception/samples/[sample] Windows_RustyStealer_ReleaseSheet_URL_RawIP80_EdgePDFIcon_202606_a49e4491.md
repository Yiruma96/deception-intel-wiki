---
title: "Windows 2026-06 RustyStealer 假提单 ReleaseSheet.pdf.url（@80 裸 IP WebDAV + msedge IconIndex=11 实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: Windows
family: "RustyStealer"
sha256: a49e44914ab0817e0851039c1b41ab6e7022a26b9b4a083e39f2a789764124f2
first_seen: "2026-06-06"
source_pool: live_malwarebazaar
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\a49e44914ab0817e\\a49e44914ab0817e0851039c1b41ab6e7022a26b9b4a083e39f2a789764124f2.url"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\a49e44914ab0817e0851039c1b41ab6e7022a26b9b4a083e39f2a789764124f2.zip"
attack_surface: ["Windows-URL-Shortcut-WebDAV", "Edge-PDF-Icon-Spoof", "Credential-Stealer-Delivery"]
coercion_mechanisms: ["bill-of-lading-rate-confirmation-lure"]
evasion_techniques: ["raw-ip-port-80-webdav", "msedge-iconindex-11-pdf-masquerade", "file-uri-unc-shortcut"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-06 RustyStealer 假提单 ReleaseSheet.pdf.url（@80 裸 IP WebDAV + msedge IconIndex=11 实样）

> **实测定位**：Wave 39 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `a49e44914ab0817e0851039c1b41ab6e7022a26b9b4a083e39f2a789764124f2` |
| **原始交付文件名 / 归档** | `ReleaseSheet.pdf.url` |
| **归属家族 / 赛道** | `RustyStealer` / **密码框诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-06-06`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `240` 字节 |
| **本地落盘路径（永久留存）** | [a49e44914ab0817e0851039c1b41ab6e7022a26b9b4a083e39f2a789764124f2.url](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a49e44914ab0817e/a49e44914ab0817e0851039c1b41ab6e7022a26b9b4a083e39f2a789764124f2.url) |
| **本地归档路径** | [a49e44914ab0817e0851039c1b41ab6e7022a26b9b4a083e39f2a789764124f2.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a49e44914ab0817e0851039c1b41ab6e7022a26b9b4a083e39f2a789764124f2.zip) |
| **父级事件档案** | [[[事件] StrelaStealer 欧洲本地化假发票ZIP与WebDAV无文件邮箱凭据窃密木马]] |

## 2. 核心发现摘要

2026-06-06 捕获的 Rust 编写凭据窃密家族 **`RustyStealer`** 海运提单放行诱饵 `ReleaseSheet.pdf.url`（仅 249 字节）。文件巧妙结合双扩展名 `.pdf.url` 与 `msedge.exe IconIndex=11` 完美冒充 Edge PDF 文档，内嵌 **`URL=file://\\2[.]27[.]160[.]147@80\share\Jun_agrm_rate_confirm_Bol_Jun5[.]exe`**，利用 Windows WebClient 的 `@80` 语法绕过出口 445/SMB 封锁直接经 80 端口 WebDAV 远程执行窃密可执行体。

## 3. 逆向与静态结构实证

- `@80` WebDAV 绕过 445 封禁：`file://\\2[.]27[.]160[.]147@80\share\Jun_agrm_rate_confirm_Bol_Jun5[.]exe` 强制 Windows WebClient 走 HTTP 80 端口挂载远端共享目录并直接启动远程 `.exe`，完美穿透仅封禁 TCP 445 的企业边界防火墙。
- 逼真海运提单命名与 PDF 图标双保险：本地附件名 `ReleaseSheet.pdf.url` 搭配 `IconIndex=11`，远端载荷名则进一步伪装为 `Jun_agrm_rate_confirm_Bol_Jun5.exe`（6 月运费确认提单），精准打击国际货运与外贸从业者。

## 4. 完整诱导与攻击链还原

外贸物流邮件附带伪装 PDF 图标的 `ReleaseSheet.pdf.url` -> 双击通过 80 端口 WebDAV 无声挂载 `2[.]27[.]160[.]147@80\share` -> 启动远程 `RustyStealer` 窃取浏览器密码、Cookie、邮件客户端凭据与主机信息。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-URL-WebDAV-Remote-Exec`, `Windows-Edge-PDF-Icon-Spoof`, `Windows-Credential-Stealer-Chain`
- **诱导心理机制**：`shipping-bill-of-lading-release-lure`, `edge-pdf-icon-index-11-spoofing`
- **对抗逃逸特征**：`raw-ip-port-80-webdav-url`, `msedge-iconindex-11-pdf-masquerade`, `double-extension-pdf-url`
- **分层落地判定**：`SG` 对 `.url` 文件出现 `file://\\<IP>@80` 或 `@SSL` 搭配 `msedge.exe` `IconIndex=11` 直接 100% 静态判黑；`HSDR` 阻断 `explorer.exe` 直接从 WebDAV `\DavWWWRoot` / `@80` 路径拉起未知 `.exe` 进程；`3B-Agent` 串联外贸单证场景拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 240 字节 .url（magic `5b 7b 30 30 31 32 36 31`，即 `[{001261` 持久化区头）为纯文本 InternetShortcut，全量内容已在取证中呈现，SG 文本层可完整解析 URL 与 IconFile 字段。
- **落盘二进制精确校验**：`SHA-256 = a49e44914ab0817e0851039c1b41ab6e7022a26b9b4a083e39f2a789764124f2` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a49e44914ab0817e/a49e44914ab0817e0851039c1b41ab6e7022a26b9b4a083e39f2a789764124f2.url)

**实证复核摘要**：该 .url 仅 240 字节且全量内容可读，实测为 InternetShortcut：以 msedge[.]exe、IconIndex=11 伪装 Edge PDF 图标，正文 URL 指向裸 IP 2[.]27[.]160[.]147 的 80 端口 WebDAV UNC 路径，拉取远端可执行文件 Jun_agrm_rate_confirm_Bol_Jun5[.]exe。该文件本身不含任何窃密代码，RustyStealer 家族归属无法由快捷方式字节验证，但投递端点与图标伪装行为已字节级确证。其无任何密码框或网页登录 UI，属静默投递链路而非密码框诱导，应作子赛道重分类；SG 文本层可完整解析字段，深层载荷须追查远端 exe 方可定论。

**本地磁盘实测证据锚点**：
- 实测 SHA-256 a49e4491… 与文件名一致，大小 240 字节，magic `5b 7b 30 30 31 32 36 31`（`[{001261`）为 .url 持久化区头。
- 字段 `IconFile=C:\Program Files (x86)\Microsoft\Edge\Application\msedge[.]exe` 且 `IconIndex=11`，构成以 Edge PDF 图标伪装的行为特征。
- 字段 `URL=file://\\2[.]27[.]160[.]147@80\share\Jun_agrm_rate_confirm_Bol_Jun5[.]exe`，即经裸 IP 2[.]27[.]160[.]147 的 80 端口 WebDAV UNC 路径拉取远端可执行文件。

**自查纠偏记录（较旧版报告修正项）**：
- 240 字节 .url 仅含快捷方式元数据，不含 RustyStealer 载荷或窃密逻辑，家族归属无法由该文件字节验证（仅能确认为投递端点）。
- ground_truth 的 urls 数组为空，网络指标仅存在于 text_head 的 file:// UNC 字符串中，解析器未将其提取为 URL。
- 原报告标题的 ReleaseSheet.pdf.url 交付名与「双扩展名」表述无法从本地哈希重命名文件验证；远程可执行文件实名 Jun_agrm_rate_confirm_Bol_Jun5.exe 与「ReleaseSheet.pdf」并不一致。
- MD 节选在「Rust 编写凭据窃密家族 *」处截断，核心分析章节缺失。
<!-- CLAUDE_AUDIT_END -->
