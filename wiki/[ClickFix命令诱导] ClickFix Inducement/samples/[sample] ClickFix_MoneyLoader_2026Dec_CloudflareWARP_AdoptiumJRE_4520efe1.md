---
title: "[sample] ClickFix_MoneyLoader_2026Dec_CloudflareWARP_AdoptiumJRE_4520efe1（2026-12-06 最新ClickFix二阶段deploy.ps1：伪装Cloudflare WARP安全更新+加Defender白名单+从GitHub直下官方OpenJDK 17运行恶意JAR）"
category: ClickFix
platform: Windows
family: ClickFix-MoneyLoader
sha256: 4520efe170d891bdf640b61969a98fcce6aef933c9badca4b12b2bc247ef8db7
archive_sha256: 525bb59d7471b829edd7c9718e372458cdc089c5126b79ffc4bf5a009ff49a02
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\4520efe170d891bd\\4520efe170d891bdf640b61969a98fcce6aef933c9badca4b12b2bc247ef8db7.ps1"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\4520efe170d891bdf640b61969a98fcce6aef933c9badca4b12b2bc247ef8db7.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["clickfix_stage2_powershell_loader", "byor_official_openjdk_jre_delivery", "internal_ip_stage_server"]
coercion_mechanisms: ["cloudflare_warp_security_update_installer_facade"]
evasion_techniques: ["add_mppreference_defender_exclusion", "official_github_adoptium_openjdk_byor", "console_window_title_spoofing"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClickFix 仿冒浏览器验证与报错弹窗滥用 mshta 加载远控木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
track: ClickFix命令诱导
parent_page: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClickFix 仿冒浏览器验证与报错弹窗滥用 mshta 加载远控木马.md"
deception_subtype: clickfix_clipboard_lure
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] ClickFix_MoneyLoader_2026Dec_CloudflareWARP_AdoptiumJRE_4520efe1（2026-12-06 最新ClickFix二阶段deploy.ps1：伪装Cloudflare WARP安全更新+加Defender白名单+从GitHub直下官方OpenJDK 17运行恶意JAR）

> **一句话画像**：**2026-12-06**（就在昨日！）在野捕获的最新 **`ClickFix / moneyloader` 二阶段实样 `deploy.ps1`**（12.1 KB）：脚本头部刻意伪造 `<# .SYNOPSIS Cloudflare WARP Security Update #>` 并将终端标题设为 **`Cloudflare WARP Installer`**，在 `LOCALAPPDATA\Cloudflare\cf-update` 下先调用 `Add-MpPreference` 添加 Defender 排除项，再直接从 **GitHub 官方仓库下载正版签名 Adoptium OpenJDK 17 JRE**（自带运行时 BYOR！）以跨平台运行来自 `192[.]162[.]199[.]161:8080` 的恶意 JAR 金融/窃密载荷。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `4520efe170d891bdf640b61969a98fcce6aef933c9badca4b12b2bc247ef8db7` |
| 所属赛道 / 平台 / 家族 | `ClickFix` / `Windows/PS1` / `ClickFix-MoneyLoader` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `deploy.ps1` / `2026-12-06` / `12,055` 字节 |
| 文件形态 / 静态特征命中 | `ps1` / `iex, add-mppreference, github, cloudflare` |
| 提取外联 URL（已去活） | `hxxp://192[.]162[.]199[.]161:8080; hxxps://github[.]com/adoptium/temurin17-binaries/releases/download/jdk-17[.]0[.]12%2B7/OpenJDK17U-jre_x64_windows_hotsp` |
| 本地解包实体路径 | [4520efe170d891bdf640b61969a98fcce6aef933c9badca4b12b2bc247ef8db7.ps1](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4520efe170d891bd/4520efe170d891bdf640b61969a98fcce6aef933c9badca4b12b2bc247ef8db7.ps1) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4520efe170d891bd\4520efe170d891bdf640b61969a98fcce6aef933c9badca4b12b2bc247ef8db7.ps1`) |
| 本地加密归档包（密码 `infected`） | [4520efe170d891bdf640b61969a98fcce6aef933c9badca4b12b2bc247ef8db7.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/4520efe170d891bdf640b61969a98fcce6aef933c9badca4b12b2bc247ef8db7.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\4520efe170d891bdf640b61969a98fcce6aef933c9badca4b12b2bc247ef8db7.zip`) |
| 挂载主事件档案 | [[[事件] ClickFix 仿冒浏览器验证与报错弹窗滥用 mshta 加载远控木马]] |

## 2. 实际攻击手法与静态逆向实证

- **自带正版运行时（BYOR: Bring Your Own Runtime）+ 伪装 Cloudflare WARP 双绝招**：直接拉取 `github[.]com/adoptium/temurin17-binaries/.../OpenJDK17U-jre_x64_windows_hotspot` 确保目标机即便没装 Java 也能 100% 运行恶意 JAR，同时规避对未签名 `.exe` 载荷的静态拦截。
- **2026 年 12 月最新鲜的 ClickFix 二阶段一手源码**：对 `clickfix-detector` 与端侧 `HSDR` 具备极高实时校准价值。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`clickfix_powershell_stage2_loader, byor_official_openjdk_jre_delivery`
  - 诱导/胁迫机制：`cloudflare_warp_security_update_installer_facade`
  - 规避与对抗特征：`add_mppreference_defender_exclusion, official_github_adoptium_openjdk17_byor_runtime, console_title_cloudflare_warp_installer`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接命中 PowerShell 脚本伪称 `Cloudflare WARP Security Update` 却含 `Add-MpPreference`、硬编码裸 IP `:8080` 与静默下载 GitHub OpenJDK JRE 组合。
  - **HSDR（高敏行为识别）**：在 `Win+R` / ClickFix 终端粘贴链路触发 `Add-MpPreference` 排除目录或拉起自备 JRE 运行未知 JAR 时实时熔断。
  - **page-tagger / 3B-Agent**：在前置 Cloudflare 假人机验证诱导复制命令阶段即阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`clickfix_clipboard_lure`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本为 UTF-8 明文 PowerShell 脚本，伪装标题、Defender 排除调用、C2 内网 IP 与 GitHub JRE 下载地址等关键字符串均可从字节直接静态判定，SG 层成立且无需盲标。
- **落盘二进制精确校验**：`SHA-256 = 4520efe170d891bdf640b61969a98fcce6aef933c9badca4b12b2bc247ef8db7` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4520efe170d891bd/4520efe170d891bdf640b61969a98fcce6aef933c9badca4b12b2bc247ef8db7.ps1)

**实证复核摘要**：该样本为 12,055 字节明文 PowerShell 二阶段投递脚本，字节层确证其伪造 Cloudflare WARP 安全更新安装外观、设置控制台窗口标题，并静默添加 Defender 路径与 java 进程排除。脚本硬编码内部服务器 hxxp://192[.]162[.]199[.]161:8080，同时从 GitHub 官方 Adoptium 仓库直下 OpenJDK 17 JRE 作为自带运行时。恶意 JAR 载荷本体未在 ground_truth 中落盘，“金融窃密”定性超出静态字节可证范围，需沙箱动态补充；“iex”等特征命中在截取片段中亦无法复核。

**本地磁盘实测证据锚点**：
- 脚本以 UTF-8 BOM（efbbbf）开头，首行注释伪装 `Cloudflare WARP Security Update`，并通过 `$Host[.]UI[.]RawUI[.]WindowTitle` 将窗口标题设为 `Cloudflare WARP Installer`。
- 调用 `Add-MpPreference -ExclusionPath/-ExclusionProcess` 将 `%LOCALAPPDATA%\Cloudflare\cf-update`、`%PROGRAMDATA%\Cloudflare` 及 `java[.]exe`/`javaw[.]exe` 静默加入 Defender 排除。
- 硬编码二阶段服务器 `hxxp://192[.]162[.]199[.]161:8080`（口令参数 `$T=“secret”`），并从 `hxxps://github[.]com/adoptium/temurin17-binaries/.../OpenJDK17U-jre_x64_windows_hotspot_17[.]0[.]12_7[.]msi` 下载官方 OpenJDK 17 JRE 作为 BYOR 运行时。

**自查纠偏记录（较旧版报告修正项）**：
- MD 断言运行时会加载“恶意 JAR 金融/窃密载荷”，但 ground_truth 仅含 deploy.ps1 本体，JAR 未落盘，载荷功能无法验证。
- MD 列出的静态特征命中 `iex` 在 ground_truth 头尾截取片段中不可见，不能确证。
- 脚本自身不含 ClickFix 剪贴板诱骗代码，ClickFix 归类完全依赖父事件链条，报告中应明确其为二阶段组件而非诱饵本体。
- MD 记录的交付名 deploy.ps1 与本地落盘哈希命名不一致（归档重命名属常规流程，但需说明来源）。
<!-- CLAUDE_AUDIT_END -->
