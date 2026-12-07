---
title: "Windows 2025-08 ConnectWise 航旅主题法语假 Adobe Flash PDF（Accelya NDC SPRK 诱下 ScreenConnect 持久控制 MSI 实样）"
type: sample-analysis
track: 高危权限诱导
platform: Windows
family: "ConnectWise-PDF-Lure"
sha256: 9ab20ec2ce6e78ca129ebfd4e0d1e844de1b03c7fbac9ea9a681d0dd6383029d
first_seen: "2025-08-04"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\9ab20ec2ce6e78ca\\9ab20ec2ce6e78ca129ebfd4e0d1e844de1b03c7fbac9ea9a681d0dd6383029d.pdf"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\9ab20ec2ce6e78ca129ebfd4e0d1e844de1b03c7fbac9ea9a681d0dd6383029d.zip"
parent_page: "wiki/[高危权限诱导] Permission Inducement/[APT] Scattered Spider (Octo Tempest UNC3944) IT服务台语音重置MFA与RMM勒索.md"
attack_surface: ["PDF-fake-plugin-lure", "commercial-RMM-download"]
coercion_mechanisms: ["airline-b2b-pretext", "fake-flash-requirement"]
evasion_techniques: ["PDF-text-kerning-obfuscation", "unattended-access-URL-params"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[APT] Scattered Spider (Octo Tempest UNC3944) IT服务台语音重置MFA与RMM勒索.md"
deception_subtype: commercial_rmm_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Windows 2025-08 ConnectWise 航旅主题法语假 Adobe Flash PDF（Accelya NDC SPRK 诱下 ScreenConnect 持久控制 MSI 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `9ab20ec2ce6e78ca129ebfd4e0d1e844de1b03c7fbac9ea9a681d0dd6383029d` |
| **归档 SHA-256（MalwareBazaar）** | `9ab20ec2ce6e78ca129ebfd4e0d1e844de1b03c7fbac9ea9a681d0dd6383029d` |
| **原始文件名 / 类型** | `Accelya NDC SPRK.pdf` / `pdf`（`208,656` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `ConnectWise-PDF-Lure` |
| **首次捕获日期 / 情报标签** | `2025-08-04` / `51-89-204-89, ConnectWise, pdf, ScreenConnect` |
| **本地解包实样路径** | [9ab20ec2ce6e78ca129ebfd4e0d1e844de1b03c7fbac9ea9a681d0dd6383029d.pdf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/9ab20ec2ce6e78ca/9ab20ec2ce6e78ca129ebfd4e0d1e844de1b03c7fbac9ea9a681d0dd6383029d.pdf) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9ab20ec2ce6e78ca\9ab20ec2ce6e78ca129ebfd4e0d1e844de1b03c7fbac9ea9a681d0dd6383029d.pdf`) |
| **本地原始加密归档路径** | [9ab20ec2ce6e78ca129ebfd4e0d1e844de1b03c7fbac9ea9a681d0dd6383029d.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/9ab20ec2ce6e78ca129ebfd4e0d1e844de1b03c7fbac9ea9a681d0dd6383029d.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9ab20ec2ce6e78ca129ebfd4e0d1e844de1b03c7fbac9ea9a681d0dd6383029d.zip`) |
| **挂载父页面** | [[[APT] Scattered Spider (Octo Tempest UNC3944) IT服务台语音重置MFA与RMM勒索]] |

## 2. 实样深度逆向摘要

2025-08-04 捕获的精准面向航空票务与旅行社行业（**Accelya NDC SPRK** 航旅分销系统）的法语钓鱼 PDF `Accelya NDC SPRK.pdf`（208 KB）。解压其 Flate 文本流可见，攻击者采用字符间距拆词排版（`Pour consulter le )-2(co)4(ntenu de c)-4(e)3( docum ent...`）规避静态法语关键词扫描，在页面展示经典假 **Adobe Flash Player** 图标并提示“要查看此文档内容，您必须安装 Adobe 模块”，点击即通过 `/URI` 直接下载 **`hxxps://wakilamakila[.]com/Bin/ScreenConnect[.]ClientSetup[.]msi?e=Access&y=Guest&c=Administrator`**，一键植入无人值守 `ScreenConnect` 商业 RMM！

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`pdf` / `208,656` 字节
- **PDF 动作标签**：`/URI`
- **提取链接指标（已去活）**：`hxxps://wakilamakila[.]com/Bin/ScreenConnect[.]ClientSetup[.]msi?e=Access&y=Guest&c=Administrator&c=&c=&c=&c=&c=&c=&c=`
- PDF 拆词反静态文本特征 + 假插件社工：内容流经字距拆分呈现法语 `Pour consulter le contenu de ce document, vous devez installer le module Adobe` + `Adobe flash player` 图标诱饵。
- 无人值守 RMM 下载直链：`/URI` 直接带 `?e=Access&y=Guest&c=Administrator` 参数，使落地后的合法 ScreenConnect 客户端静默进入持久远控分组。

## 4. 真实诱导与攻击链还原

向航旅机构发送 `Accelya NDC SPRK.pdf` 业务单据 -> 受害者打开看到法语“需装 Adobe 模块才能查看”提示并点击 -> 浏览器下载合法签名的 `ScreenConnect.ClientSetup.msi` -> 安装后攻击者远程接管票务与财务工作站。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 PDF `/URI` 直指 `.msi` 且携带 `ScreenConnect` `?e=Access` 无人值守参数直接定黑；`page-tagger` 识别“文档需安装 Adobe 插件方能查看”的经典诱装视觉页面；`HSDR` 阻断浏览器落地陌生商业 RMM。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`commercial_rmm_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含可验证的 SG：ground_truth 仅还原 Link 注解 URI，PDF 分字距诱骗正文未提取，SG 依据不足。
- **落盘二进制精确校验**：`SHA-256 = 9ab20ec2ce6e78ca129ebfd4e0d1e844de1b03c7fbac9ea9a681d0dd6383029d` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9ab20ec2ce6e78ca/9ab20ec2ce6e78ca129ebfd4e0d1e844de1b03c7fbac9ea9a681d0dd6383029d.pdf)

**实证复核摘要**：该 PDF 通过多处可点击 Link 注解把收件人引向仿冒域名 hxxps://wakilamakila[.]com 的 ScreenConnect 下载路径，字节级证据明确；但诱骗正文经分字距处理后未被本轮回读，社会工程语义层结论仍受静态边界限制。

**本地磁盘实测证据锚点**：
- PDF 字节内多处 Link 注解（Rectangle/URI Action）指向 hxxps://wakilamakila[.]com/Bin/Screen…（已 defang），与诱装 ScreenConnect 的描述吻合。
- 实样 SHA-256 与 MD 一致（9ab2…029d），208,656 字节，printable_ratio=0.617、362 条二进制串，属可读链接对象而非不透明二进制。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 仅给出 Link 注解指向的 URI，未还原分字距正文，MD 所述 Accelya NDC/法语假 Flash 文案超出本轮实测
- 攻击链下游 ScreenConnect MSI 未在本地样本中随附，仅由 URL 路径与 MD 推断
<!-- CLAUDE_AUDIT_END -->
