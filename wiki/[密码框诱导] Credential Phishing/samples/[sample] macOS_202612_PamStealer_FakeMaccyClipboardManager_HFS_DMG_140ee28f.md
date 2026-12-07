---
type: sample-analysis
title: "macOS 2026-12 PamStealer（首次入库实样）仿冒开源剪贴板工具 Maccy.dmg（734 KB HFS 压缩镜像，借开发者刚需工具投毒窃取钥匙串与双弹窗口令实样）"
track: "密码框诱导"
platform: "macOS"
family: "PamStealer-FakeMaccy-DMG"
sha256: "140ee28ff5371a780cab77a98dd37f9967175d2b000ef37464af5ed71068e5c1"
sample_date: "2026-12-04"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/140ee28ff5371a78/140ee28ff5371a780cab77a98dd37f9967175d2b000ef37464af5ed71068e5c1.dmg"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/140ee28ff5371a780cab77a98dd37f9967175d2b000ef37464af5ed71068e5c1.zip"
parent_page: "[事件] 滥用TestFlight与企业签名分发假Web3钱包及macOS_PamStealer双弹窗窃密.md"
attack_surface: ["macOS-DMG-TrojanizedOpenSourceApp", "macOS-Fake-Password-Modal"]
coercion_mechanisms: ["forged-maccy-opensource-clipboard-manager-dmg-lure"]
evasion_techniques: ["zlib-udif-apple-hfs-dmg-wrapper", "popular-developer-utility-seo-poisoning"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# macOS 2026-12 PamStealer（首次入库实样）仿冒开源剪贴板工具 Maccy.dmg（734 KB HFS 压缩镜像，借开发者刚需工具投毒窃取钥匙串与双弹窗口令实样）

> 归属主线：`密码框诱导` | 平台：`macOS` | 家族：`PamStealer-FakeMaccy-DMG` | 关联事件页：[[[事件] 滥用TestFlight与企业签名分发假Web3钱包及macOS_PamStealer双弹窗窃密]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `140ee28ff5371a780cab77a98dd37f9967175d2b000ef37464af5ed71068e5c1` |
| **归档 SHA-256（MalwareBazaar）** | `140ee28ff5371a780cab77a98dd37f9967175d2b000ef37464af5ed71068e5c1` |
| **原始样本名 / 格式 / 体积** | `Maccy.dmg` / `dmg` / `734,038` bytes |
| **捕获时间 / 家族标签** | `2026-12-04` / `PamStealer-FakeMaccy-DMG` |
| **本地解压样本路径（永久留存）** | [140ee28ff5371a780cab77a98dd37f9967175d2b000ef37464af5ed71068e5c1.dmg](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/140ee28ff5371a78/140ee28ff5371a780cab77a98dd37f9967175d2b000ef37464af5ed71068e5c1.dmg) |
| **本地原始加密归档（永久留存）** | [140ee28ff5371a780cab77a98dd37f9967175d2b000ef37464af5ed71068e5c1.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/140ee28ff5371a780cab77a98dd37f9967175d2b000ef37464af5ed71068e5c1.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-12-04 实时捕获的 **全库首例新兴 macOS 窃密器 `PamStealer` 实样——冒充极受欢迎的开源 macOS 剪贴板管理工具 `Maccy.dmg`**（734 KB UDIF `zlib` 压缩 Apple HFS 磁盘镜像，含 `HUN`/`PamStealer` 情报标签）。剪贴板管理器是开发者与重度办公用户的高频刚需工具（且天然需要高权限），黑产通过搜索引擎广告或克隆下载站投放伪造 `Maccy.dmg`，诱导用户绕过 Gatekeeper 启动后以双弹窗骗取 macOS 管理员口令并收割 Keychain、浏览器密码与加密钱包，补齐本库对 2026 年底最新 macOS 窃密新秀的实样覆盖。

### 实测字节级取证证据
- UDIF 压缩 HFS 磁盘镜像与 `PamStealer` 情报实证：头部 `78da6360`（zlib 流），尾部 Apple Plist 声明 `disk image (Apple_HFS : 4)`（734,038 字节，标签 `dmg / HUN / PamStealer`）。

## 3. 端到端诱骗与执行链条

借 SEO/假官网诱骗 macOS 用户下载 `Maccy.dmg` -> 挂载并按图解绕过 Gatekeeper 启动 -> 触发 `PamStealer` 高仿系统密码弹窗窃取开机密码、钥匙串与浏览器凭据。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对冒充知名开源工具（Maccy/Homebrew/iTerm 等）却缺少对应开发者官方签名/公证的 `.dmg` 镜像即刻高危标黑；`HSDR` 阻断挂卷启动程序诱导系统密码输入并读取钥匙串。
