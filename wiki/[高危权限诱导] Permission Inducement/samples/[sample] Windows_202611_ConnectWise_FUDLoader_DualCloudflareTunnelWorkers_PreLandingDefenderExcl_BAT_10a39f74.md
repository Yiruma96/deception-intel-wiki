---
type: sample-analysis
title: "Windows 2026-11 ConnectWise 商业 FUD 级加载器 Install_Adobe_PDF_loader.bat（显式 FUD_SESSION_ESCAPE 开关 + TryCloudflare/仿币安 Workers 双备 + 落盘前抢先加 Defender 排除实样）"
track: "高危权限诱导"
platform: "Windows"
family: "ConnectWise-FUDLoader-BAT"
sha256: "10a39f74479358733c65ec9781dbaa54c8912dc9bd5a4ae47353ca3dfec5058e"
sample_date: "2026-11-24"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/10a39f7447935873/10a39f74479358733c65ec9781dbaa54c8912dc9bd5a4ae47353ca3dfec5058e.bat"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/10a39f74479358733c65ec9781dbaa54c8912dc9bd5a4ae47353ca3dfec5058e.zip"
parent_page: "[事件] 模糊文档遮罩叠加BitB画中画假Adobe PDF更新弹窗诱装ScreenConnect.md"
attack_surface: ["Windows-Commercial-RMM-Abuse", "Windows-Defender-PreLanding-Tampering", "Serverless-Cloudflare-C2-Abuse"]
coercion_mechanisms: ["fake-adobe-pdf-installer-admin-uac-prompt-lure"]
evasion_techniques: ["explicit-fud-builder-config-flags-session-escape", "dual-trycloudflare-and-binance-typosquat-workers-fallback", "pre-landing-add-mppreference-defender-exclusion", "sha256-and-exact-bytesize-payload-integrity-check"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-11 ConnectWise 商业 FUD 级加载器 Install_Adobe_PDF_loader.bat（显式 FUD_SESSION_ESCAPE 开关 + TryCloudflare/仿币安 Workers 双备 + 落盘前抢先加 Defender 排除实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`ConnectWise-FUDLoader-BAT` | 关联事件页：[[[事件] 模糊文档遮罩叠加BitB画中画假Adobe PDF更新弹窗诱装ScreenConnect]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `10a39f74479358733c65ec9781dbaa54c8912dc9bd5a4ae47353ca3dfec5058e` |
| **归档 SHA-256（MalwareBazaar）** | `10a39f74479358733c65ec9781dbaa54c8912dc9bd5a4ae47353ca3dfec5058e` |
| **原始样本名 / 格式 / 体积** | `Install_Adobe_PDF_loader.bat` / `bat` / `3,210` bytes |
| **捕获时间 / 家族标签** | `2026-11-24` / `ConnectWise` |
| **本地解压样本路径（永久留存）** | [10a39f74479358733c65ec9781dbaa54c8912dc9bd5a4ae47353ca3dfec5058e.bat](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/10a39f7447935873/10a39f74479358733c65ec9781dbaa54c8912dc9bd5a4ae47353ca3dfec5058e.bat) |
| **本地原始加密归档（永久留存）** | [10a39f74479358733c65ec9781dbaa54c8912dc9bd5a4ae47353ca3dfec5058e.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/10a39f74479358733c65ec9781dbaa54c8912dc9bd5a4ae47353ca3dfec5058e.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-11-24 实时捕获的 **堪称 2026 商业化 FUD（Fully Undetectable）RMM 投放器教科书的 `Install_Adobe_PDF_loader.bat`**（3,210 字节）。样本以清晰工程脚本完整暴露了现代地下 FUD 生成器的五项工业级特性：（1）**双无服务器云备灾下载源**——主源为临时隧道 `hxxps://multimedia-penetration-gba-perry[.]trycloudflare[.]com`，备源为拼写仿冒币安的 Cloudflare Workers **`hxxps://real[.]binace-com-e46[.]workers[.]dev`**；（2）**严格体积+SHA-256 校验**（`WANT=10260480`、`WANT_HASH=b3204b13...`）防蜜罐篡改；（3）**显式 FUD 配置头**（`FUD_VENDOR=GoogleUpdateSetup`、`FUD_SESSION_ESCAPE=1`、`FUD_HIDE_DROP=1`、`FUD_COPY_SELF=1`）；（4）**交互式中文/英文友好话术骗过 UAC**（`[*] Administrator rights required - re-launching, please accept the prompt...` -> `Start-Process '%~f0' -Verb RunAs`）；（5）**载荷落盘前抢先致盲 Windows Defender**（`rem --- exclude our files BEFORE anything lands on disk ---` -> 批量将 `%TEMP%\Install_Adobe_PDF_setup.msi`、`%TEMP%\svchost.exe`、`%LOCALAPPDATA%\GoogleUpdateSetup` 加入 `Add-MpPreference -ExclusionPath`）！

### 实测字节级取证证据
- 双 Cloudflare 备灾 + FUD 配置 + 落盘前加排除全量铁证：`U1=hxxps://multimedia-penetration-gba-perry[.]trycloudflare[.]com`、`F1=hxxps://real[.]binace-com-e46[.]workers[.]dev`、`FUD_VENDOR=GoogleUpdateSetup`、`FUD_SESSION_ESCAPE=1`、`Add-MpPreference -ExclusionPath '%TEMP%\Install_Adobe_PDF_setup[.]msi','%TEMP%\svchost[.]exe','%LOCALAPPDATA%\GoogleUpdateSetup'`。

## 3. 端到端诱骗与执行链条

冒充 Adobe PDF 安装器诱导运行 `.bat` 并同意管理员 UAC -> 载荷下载前先批量写入 Defender 排除路径 -> 双源校验下载 10.26 MB `ConnectWise` MSI 并隐蔽驻留为 `GoogleUpdateSetup`。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对脚本含 `Add-MpPreference -ExclusionPath` + `trycloudflare.com`/`workers.dev` + `RunAs` 自提权 100% 静态判黑；`HSDR` 对非管理进程向 Defender 添加 `%TEMP%` 排除目录实施不可绕过硬拦截。
