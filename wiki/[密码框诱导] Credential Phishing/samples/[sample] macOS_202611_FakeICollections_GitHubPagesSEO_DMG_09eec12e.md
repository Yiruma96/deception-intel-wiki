---
type: sample-analysis
title: "macOS 2026-11 滥用 GitHub Pages 托管的仿冒桌面整理软件 iCollections_9.7.2.dmg（657 KB 伪版本号 DMG 钓鱼分发实样）"
track: "密码框诱导"
platform: "macOS"
family: "macOS-GitHubPages-FakeApp-DMG"
sha256: "09eec12e7b01dd16bb04606e5f3c9e27bab9ac2af9c52878aac46d8f07ca8dee"
sample_date: "2026-11-03"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/09eec12e7b01dd16/09eec12e7b01dd16bb04606e5f3c9e27bab9ac2af9c52878aac46d8f07ca8dee.dmg"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/09eec12e7b01dd16bb04606e5f3c9e27bab9ac2af9c52878aac46d8f07ca8dee.zip"
parent_page: "[事件] Poseidon Stealer借搜索广告伪造macOS软件DMG引导右键打开并弹假密码框案.md"
attack_surface: ["macOS-DMG-GitHubPages-Hosting", "macOS-Fake-Password-Modal"]
coercion_mechanisms: ["forged-icollections-macos-desktop-utility-github-io-lure"]
evasion_techniques: ["legitimate-github-io-pages-trust-abuse", "compressed-udif-hfs-dmg-delivery"]
solvable_layers: ["SG", "page-tagger", "HSDR", "3B-Agent"]
---

# macOS 2026-11 滥用 GitHub Pages 托管的仿冒桌面整理软件 iCollections_9.7.2.dmg（657 KB 伪版本号 DMG 钓鱼分发实样）

> 归属主线：`密码框诱导` | 平台：`macOS` | 家族：`macOS-GitHubPages-FakeApp-DMG` | 关联事件页：[[[事件] Poseidon Stealer借搜索广告伪造macOS软件DMG引导右键打开并弹假密码框案]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `09eec12e7b01dd16bb04606e5f3c9e27bab9ac2af9c52878aac46d8f07ca8dee` |
| **归档 SHA-256（MalwareBazaar）** | `09eec12e7b01dd16bb04606e5f3c9e27bab9ac2af9c52878aac46d8f07ca8dee` |
| **原始样本名 / 格式 / 体积** | `iCollections_9.7.2.dmg` / `dmg` / `657,767` bytes |
| **捕获时间 / 家族标签** | `2026-11-03` / `macOS-GitHubPages-FakeApp-DMG` |
| **本地解压样本路径（永久留存）** | [09eec12e7b01dd16bb04606e5f3c9e27bab9ac2af9c52878aac46d8f07ca8dee.dmg](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/09eec12e7b01dd16/09eec12e7b01dd16bb04606e5f3c9e27bab9ac2af9c52878aac46d8f07ca8dee.dmg) |
| **本地原始加密归档（永久留存）** | [09eec12e7b01dd16bb04606e5f3c9e27bab9ac2af9c52878aac46d8f07ca8dee.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/09eec12e7b01dd16bb04606e5f3c9e27bab9ac2af9c52878aac46d8f07ca8dee.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-11-03 实时捕获的 **滥用 `github.io` 合法托管域名分发假 macOS 桌面效率工具的 `iCollections_9.7.2.dmg`**（657 KB 压缩 UDIF HFS 镜像，情报关联 `icollections-github-io`）。黑产批量注册高仿正版付费 Mac 工具的 GitHub Pages 站点（享受 `*.github.io` 极高域名信誉与免费 HTTPS），标注逼真版本号 `9.7.2` 吸引寻求免费破解版的 Mac 用户下载仅 657 KB 的超小 DMG（远小于正常正版桌面软件体积），落地窃密载荷骗取系统口令与钱包资产。

### 实测字节级取证证据
- GitHub Pages 分发超小假安装包实证：文件名 `iCollections_9.7.2.dmg`（仅 657,767 字节，标签 `dmg / icollections-github-io`），内含 HFS 分区映射 Plist。

## 3. 端到端诱骗与执行链条

搜索破解版 Mac 工具进入高仿 `icollections.github.io` 页面 -> 下载并挂载 657 KB 假 `iCollections_9.7.2.dmg` -> 引导绕过 Gatekeeper 运行窃密载荷并弹出假系统密码框。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, page-tagger, HSDR, 3B-Agent`
- **分层检出与防御落地**：`page-tagger` 标记在 `github.io` 等静态托管页提供付费 Mac 商业软件“免费 DMG 下载”高危钓鱼页；`SG` 与 `HSDR` 联合拦截未公证超小仿冒 DMG 启动后的窃密与弹框行为。
