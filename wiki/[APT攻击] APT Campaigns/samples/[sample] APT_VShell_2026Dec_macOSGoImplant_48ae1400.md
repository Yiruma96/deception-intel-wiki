---
title: "[sample] APT_VShell_2026Dec_macOSGoImplant_48ae1400（2026-12-06最新活跃VShell macOS Go远控后门7.5MB：LaunchAgents驻留与182.16.98.90 C2实样）"
category: APT攻击
platform: macOS
family: VShell
sha256: 48ae14001241885e9aa3223508b1cd382df884c569c5fc9cc0a8ca67e9d64f64
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\48ae14001241885e\48ae14001241885e9aa3223508b1cd382df884c569c5fc9cc0a8ca67e9d64f64.macho"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\48ae14001241885e9aa3223508b1cd382df884c569c5fc9cc0a8ca67e9d64f64.zip"
source_pool: MalwareBazaar_Live
first_seen: "2026-12-06"
attack_surface:
  - macos_go_apt_backdoor_implant
  - macos_launchagent_persistence
coercion_mechanisms:
  - post_exploitation_or_trojan_loader_stage
evasion_techniques:
  - 7_5mb_unsigned_go_macho_binary
  - launchd_persistence_dec2026_c2_rotation
solvable_layers:
  - SG
  - HSDR
parent_event: "[APT] VShell 跨平台Go远控后门macOS与Linux定向渗透及持久化驻留.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
---

# [sample] APT_VShell_2026Dec_macOSGoImplant_48ae1400（2026-12-06最新活跃VShell macOS Go远控后门7.5MB：LaunchAgents驻留与182.16.98.90 C2实样）

> **一句话画像**：**2026-12-06**（就在昨日！）在野最新捕获的 7.54 MB `VShell` macOS Go 语言远控后门实样（`vshell_182_16_98_90_d64`，同期亦捕获 ARM64 变体 `68112aee7694` 指向 `115[.]89[.]98[.]94`）：无苹果开发者签名，内置 `LaunchAgents/LaunchDaemons` 持久化例程，证实该跨平台 APT 后门截至 2026 年 12 月仍在高频轮换 C2 持续活跃。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `48ae14001241885e9aa3223508b1cd382df884c569c5fc9cc0a8ca67e9d64f64` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `macOS` / `VShell` |
| 样本来源池 | `MalwareBazaar_Live`（实样已永久落盘本地仓库） |
| 原始文件名 / 首次捕获 / 体积 | `vshell_182_16_98_90_d64_48ae14001241.macho` / `2026-12-06` / `7,539,904` 字节 |
| Mach-O 行为与签名 | `certs=无签名` / `behav=launchd` |
| 本地解包实体路径 | [48ae14001241885e9aa3223508b1cd382df884c569c5fc9cc0a8ca67e9d64f64.macho](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/48ae14001241885e/48ae14001241885e9aa3223508b1cd382df884c569c5fc9cc0a8ca67e9d64f64.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\48ae14001241885e\48ae14001241885e9aa3223508b1cd382df884c569c5fc9cc0a8ca67e9d64f64.macho`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [48ae14001241885e9aa3223508b1cd382df884c569c5fc9cc0a8ca67e9d64f64.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/48ae14001241885e9aa3223508b1cd382df884c569c5fc9cc0a8ca67e9d64f64.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\48ae14001241885e9aa3223508b1cd382df884c569c5fc9cc0a8ca67e9d64f64.zip`) |
| 挂载主事件档案 | [[[APT] VShell 跨平台Go远控后门macOS与Linux定向渗透及持久化驻留]] |

## 2. 实际攻击手法与静态逆向实证

- **2026-12 最新活跃双架构 APT 实证**：与 Wave 11 纳管的早先 VShell 样本对照可见同一框架持续向 macOS x86_64/ARM64 投递，由 `SG`（无签名大体积 Go Mach-O + launchd 模板）与 `HSDR` 持久化监测拦截。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_go_apt_backdoor_implant, macos_launchagent_persistence`
  - 诱导/胁迫机制：`post_exploitation_or_trojan_loader_stage`
  - 规避与对抗特征：`7_5mb_unsigned_go_macho_binary, launchd_persistence_dec2026_c2_rotation`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书绑定、泄露 AOSP 测试密钥 / NP 南京默认证书 / `CN=Th` 团伙指纹、Unicode 跨字符集同形字归一化、BadPack ZIP 篡改、零无障碍极简 `HCE`/`VpnService`/`InMemoryDexLoader` 结构及 SVG/HTML 混淆脚本特征。
  - **HSDR（高敏行为识别）**：实时监测 `BlackoutVpnService` 本地流量黑洞、纯内存 DEX 加载、`PackageInstaller` 会话安装、NFC APDU 转发、LaunchAgents 驻留及可疑后台遥测回传。
  - **page-tagger / 3B-Agent（语义研判）**：在真实渲染态识别 Booking Extranet 克隆、反 Burp 解码后的外贸登录页、MIME 德语发票域背离、假 `TWINT ID` 贴卡引导及假 `Google Meet` 安全补丁恐吓（并对无可见 UI 的浏览器内存漏洞路由页诚实划界为 `Out-of-Scope-UI-Boundary`）。
