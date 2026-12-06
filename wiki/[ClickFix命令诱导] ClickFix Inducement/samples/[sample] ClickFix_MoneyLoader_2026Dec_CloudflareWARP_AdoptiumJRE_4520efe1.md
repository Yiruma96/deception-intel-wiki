---
title: "[sample] ClickFix_MoneyLoader_2026Dec_CloudflareWARP_AdoptiumJRE_4520efe1（2026-12-06 最新ClickFix二阶段deploy.ps1：伪装Cloudflare WARP安全更新+加Defender白名单+从GitHub直下官方OpenJDK 17运行恶意JAR）"
category: ClickFix
platform: Windows/PS1
family: ClickFix-MoneyLoader
sha256: 4520efe170d891bdf640b61969a98fcce6aef933c9badca4b12b2bc247ef8db7
archive_sha256: 525bb59d7471b829edd7c9718e372458cdc089c5126b79ffc4bf5a009ff49a02
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4520efe170d891bd\4520efe170d891bdf640b61969a98fcce6aef933c9badca4b12b2bc247ef8db7.ps1"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\4520efe170d891bdf640b61969a98fcce6aef933c9badca4b12b2bc247ef8db7.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - clickfix_powershell_stage2_loader
  - byor_official_openjdk_jre_delivery
coercion_mechanisms:
  - cloudflare_warp_security_update_installer_facade
evasion_techniques:
  - add_mppreference_defender_exclusion
  - official_github_adoptium_openjdk17_byor_runtime
  - console_title_cloudflare_warp_installer
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] ClickFix 仿冒浏览器验证与报错弹窗滥用 mshta 加载远控木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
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
