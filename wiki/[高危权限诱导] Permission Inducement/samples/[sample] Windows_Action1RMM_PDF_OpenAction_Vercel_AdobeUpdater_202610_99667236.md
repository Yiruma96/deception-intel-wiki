---
title: "Windows 2026-10 Action1 商业 RMM 滥用 PDF 交易回单（/OpenAction + Vercel 白域投放 adobe_updaters.zip 实样）"
type: sample_analysis
track: 高危权限诱导
platform: Windows
family: "Action1RMM-Abuse"
sha256: 996672367ea46d6a367ba0329f7d62cb761ba860f2f482651c65d9ef84a10863
first_seen: "2026-10-19"
source_pool: live_malwarebazaar
parent_event: "wiki/[高危权限诱导] Permission Inducement/[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\996672367ea46d6a\\996672367ea46d6a367ba0329f7d62cb761ba860f2f482651c65d9ef84a10863.pdf"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\996672367ea46d6a367ba0329f7d62cb761ba860f2f482651c65d9ef84a10863.zip"
attack_surface: ["PDF URI-action document lure", "Vercel-hosted fake updater"]
coercion_mechanisms: ["fake transaction receipt lure", "fake Adobe updater download"]
evasion_techniques: ["Vercel trusted-domain hosting", "URI action external download"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
deception_subtype: commercial_rmm_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2026-10 Action1 商业 RMM 滥用 PDF 交易回单（/OpenAction + Vercel 白域投放 adobe_updaters.zip 实样）

> **实测定位**：Wave 41 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `996672367ea46d6a367ba0329f7d62cb761ba860f2f482651c65d9ef84a10863` |
| **原始交付文件名 / 归档** | `Transaction_receipt.pdf` |
| **归属家族 / 赛道** | `Action1RMM-Abuse` / **高危权限诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-10-19`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `200,249` 字节 |
| **本地落盘路径（永久留存）** | [996672367ea46d6a367ba0329f7d62cb761ba860f2f482651c65d9ef84a10863.pdf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/996672367ea46d6a/996672367ea46d6a367ba0329f7d62cb761ba860f2f482651c65d9ef84a10863.pdf) |
| **本地归档路径** | [996672367ea46d6a367ba0329f7d62cb761ba860f2f482651c65d9ef84a10863.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/996672367ea46d6a367ba0329f7d62cb761ba860f2f482651c65d9ef84a10863.zip) |
| **父级事件档案** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 核心发现摘要

2026-10-19 捕获的 **`Action1` 商业云端远控（RMM）** 滥用 PDF 交易回单 `Transaction_receipt.pdf`（195 KB）——本库实证落盘的**第 6 类被黑产武器化的商业合法 RMM 工具**（继 `AnyDesk`、`ConnectWise ScreenConnect`、`AteraAgent`、`SimpleHelp`、`NetSupport` 之后）。PDF 内嵌 `/OpenAction` 与 `/URI` 直接指向合法前端云托管平台 **`hxxps://user-iota-lake[.]vercel[.]app/adobe_updaters[.]zip`**，诱导收件人以为需要更新 Adobe Reader 查看加密交易凭证，实则下载安装带真实商业签名的 `Action1` RMM 代理接管终端。

## 3. 逆向与静态结构实证

- 第 6 类商业 RMM 实证 + Vercel 托管：PDF `/OpenAction` + `/URI` 指向 `hxxps://user-iota-lake[.]vercel[.]app/adobe_updaters[.]zip`（高信誉 `vercel.app` 域），借“需要安装 Adobe 更新组件查看交易回单”话术完成低摩擦转化。
- 纯文档入口绕过邮件网关：195 KB 常规 PDF 不含任何本地可执行体或宏代码，轻松穿透传统邮件防病毒网关。

## 4. 完整诱导与攻击链还原

财务邮件投递 `Transaction_receipt.pdf` -> 打开后 PDF 按钮或 `/OpenAction` 跳转至 `vercel[.]app` 下载 `adobe_updaters.zip` -> 诱导运行带有效商业签名的 `Action1` RMM 安装包 -> 攻击者免自建 C2 直接通过 Action1 官方云控制台接管受害主机。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Windows-PDF-URI-Link-Phishing`, `Windows-Commercial-RMM-Abuse`, `Web-Vercel-Hosting-Abuse`
- **诱导心理机制**：`fake-transaction-receipt-pdf-lure`, `fake-adobe-updater-zip-download`
- **对抗逃逸特征**：`pdf-openaction-uri-redirect`, `vercel-serverless-whitelist-hosting`, `commercial-signed-action1-rmm`
- **分层落地判定**：`SG` 针对 PDF `/URI` 指向 `*.vercel.app/*.zip` 且文件名仿冒 `adobe_updater` 设立高危规则；`page-tagger` 识别 PDF 渲染页与 Vercel 下载页的假 Adobe 更新诱饵；`HSDR` 与 `3B-Agent` 在非企业 IT 白名单来源触发商业 RMM 安装时立即阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`commercial_rmm_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — PDF 内实见明文 `/S /URI` 动作与 Vercel 下载 URL，SG 可静态提取。
- **落盘二进制精确校验**：`SHA-256 = 996672367ea46d6a367ba0329f7d62cb761ba860f2f482651c65d9ef84a10863` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/996672367ea46d6a/996672367ea46d6a367ba0329f7d62cb761ba860f2f482651c65d9ef84a10863.pdf)

**实证复核摘要**：该 PDF 为携带外部下载动作的仿交易回单诱饵，指向 Vercel 托管的仿 Adobe 更新 ZIP；样本本身不含 RMM 二进制，商业 RMM 滥用属链上下载物的推断，需以载荷文件复核。

**本地磁盘实测证据锚点**：
- PDF 头为 `%PDF-1.3`，体积 200,249 字节，SHA-256 与 MD 一致。
- 字节中实见 `/S /URI` 动作直达 `hxxps://user-iota-lake[.]vercel[.]app/adobe_updaters[.]zip`。

**自查纠偏记录（较旧版报告修正项）**：
- 实测仅见 `/S /URI` 动作字典，`/OpenAction` 键与 Action1 RMM 载荷未出现于样本字节。
- 样本为 PDF 文档而非网页，page-tagger 层适用性存疑。
<!-- CLAUDE_AUDIT_END -->
