---
title: "macOS 2026-01 MacSync 伪造独立/Web3 游戏镜像 oathBound.dmg（113 KB UDIF koly 镜像封装 OathboundLegends 实样）"
type: sample-analysis
track: "密码框诱导"
platform: "macOS"
family: "MacSync-FakeGame-DMG"
sha256: "cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59"
first_seen: "2026-01-03"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\cbe6067a9e1a2f40\cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59.dmg"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59.zip"
parent_page: "[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场.md"
attack_surface: ["macOS-DMG-FakeGame-Trojan", "macOS-Keychain-Credential-Theft"]
coercion_mechanisms: ["fake-indie-web3-game-oathbound-legends-playtest-lure"]
evasion_techniques: ["compact-113kb-udif-koly-dmg-image", "web3-game-playtest-social-engineering"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# macOS 2026-01 MacSync 伪造独立/Web3 游戏镜像 oathBound.dmg（113 KB UDIF koly 镜像封装 OathboundLegends 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59` |
| **归档 SHA-256（MalwareBazaar）** | `cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59` |
| **原始文件名 / 类型** | `oathBound_cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59.dmg` / `dmg`（`113,986` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `macOS` / `MacSync-FakeGame-DMG` |
| **首次捕获日期 / 情报标签** | `2026-01-03` / `dmg, infostealer, MacSync` |
| **本地解包实样路径** | [cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59.dmg](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/cbe6067a9e1a2f40/cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59.dmg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\cbe6067a9e1a2f40\cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59.dmg`) |
| **本地原始加密归档路径** | [cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59.zip`) |
| **挂载父页面** | [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |

## 2. 实样深度逆向摘要

2026-01-03 实时捕获的 **`MacSync` macOS 完整磁盘镜像诱饵 `oathBound.dmg`**（113,986 字节，标准 UDIF 尾部魔数 `koly`）。镜像卷名直指虚构独立/链游测试项目 **`OathboundLegends-8d99f0aa...`**——与朝鲜/东欧团伙高频使用的“Discord/X 私信邀请试玩新发布 Web3 游戏”社工剧本高度契合！仅 113 KB 的极小体积（绝不可能是真正的图形游戏）却封装了触发 `MacSync` 无文件云端弹窗窃密的启动载荷，精准收割游戏测试者与 Web3 玩家的 macOS 钥匙串与加密钱包。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`dmg` / `113,986` 字节
- **文件头魔数**：`0x78016360`
- 体积与伪装游戏主题的绝对矛盾：宣称图形游戏 `OathboundLegends` 的 `.dmg` 实际仅 113 KB（`koly` UDIF 头），远小于任何真实 macOS 游戏包体。
- 补齐 `MacSync` 从 `.dmg` 镜像（本例）到 `.zsh` 云端流式 `curl | osascript`（第 43 波 `cd86aee4`）的完整上下游链路。

## 4. 真实诱导与攻击链还原

通过 Discord/X 邀请 Web3 玩家试玩“新链游 `OathboundLegends`” -> 诱骗挂载仅 113 KB 的 `oathBound.dmg` 并按指引右键打开或拖入终端 -> 触发 `MacSync` 假系统密码弹窗盗取钥匙串与硬件/插件钱包。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对极小体积（`< 1 MB`）却冒充大型游戏/软件且未公证的 `.dmg` 直接标高危；`HSDR` 与 `page-tagger` 拦截由挂载卷启动的终端/密码弹窗窃密行为。
