---
type: sample-analysis
title: "macOS 2025-10 OdysseyStealer 苹果磁盘映像 Launcher.dmg（283 KB HFS 压缩镜像载体 + 绕过 Gatekeeper 诱骗终端/拖拽执行窃密实样）"
track: "密码框诱导"
platform: "macOS"
family: "OdysseyStealer-Launcher-DMG"
sha256: "fb6c9a88868e86f25f55ebe9c21670c7c588306a0d3d899690f4bf5a97cb596e"
sample_date: "2025-10-13"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/fb6c9a88868e86f2/fb6c9a88868e86f25f55ebe9c21670c7c588306a0d3d899690f4bf5a97cb596e.dmg"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/fb6c9a88868e86f25f55ebe9c21670c7c588306a0d3d899690f4bf5a97cb596e.zip"
parent_page: "[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场.md"
attack_surface: ["macOS-DMG-DiskImage-Delivery", "macOS-Fake-Password-Modal"]
coercion_mechanisms: ["macos-launcher-dmg-gatekeeper-bypass-lure"]
evasion_techniques: ["compressed-udif-apple-hfs-dmg-container", "clickfix-or-drag-terminal-quarantine-bypass"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# macOS 2025-10 OdysseyStealer 苹果磁盘映像 Launcher.dmg（283 KB HFS 压缩镜像载体 + 绕过 Gatekeeper 诱骗终端/拖拽执行窃密实样）

> 归属主线：`密码框诱导` | 平台：`macOS` | 家族：`OdysseyStealer-Launcher-DMG` | 关联事件页：[[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `fb6c9a88868e86f25f55ebe9c21670c7c588306a0d3d899690f4bf5a97cb596e` |
| **归档 SHA-256（MalwareBazaar）** | `fb6c9a88868e86f25f55ebe9c21670c7c588306a0d3d899690f4bf5a97cb596e` |
| **原始样本名 / 格式 / 体积** | `Launcher.dmg` / `dmg` / `283,026` bytes |
| **捕获时间 / 家族标签** | `2025-10-13` / `OdysseyStealer` |
| **本地解压样本路径（永久留存）** | [fb6c9a88868e86f25f55ebe9c21670c7c588306a0d3d899690f4bf5a97cb596e.dmg](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/fb6c9a88868e86f2/fb6c9a88868e86f25f55ebe9c21670c7c588306a0d3d899690f4bf5a97cb596e.dmg) |
| **本地原始加密归档（永久留存）** | [fb6c9a88868e86f25f55ebe9c21670c7c588306a0d3d899690f4bf5a97cb596e.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/fb6c9a88868e86f25f55ebe9c21670c7c588306a0d3d899690f4bf5a97cb596e.zip) |

## 2. 核心逆向发现与攻击手法剖析

2025-10-13 捕获的 macOS 新一代顶流 MaaS 窃密器 **`OdysseyStealer` 独立版本磁盘映像载体 `Launcher.dmg`**（283 KB UDIF 压缩 Apple HFS 镜像，XML plist 尾部含 `disk image (Apple_HFS : 4)`，与第 46 波 `4670b878` 独立构建，形成跨版本 DMG 对照证据）。样本以精简 283 KB 体积快速投递并结合图标/README 引导用户右键打开或拖拽至 Terminal 运行内部 `Launcher`（实为编译期加密 Fat Mach-O），在剥离隔离属性后弹出高仿 macOS 系统密码框窃取登录密码、Keychain 与 100+ 加密钱包及浏览器凭据。

### 实测字节级取证证据
- UDIF Apple HFS 压缩磁盘镜像结构实证：尾部标准 Apple Plist 声明 `<string>disk image (Apple_HFS : 4)</string>`（283,026 字节，SHA-256 `fb6c9a8886...`）。

## 3. 端到端诱骗与执行链条

由假软件下载页或钓鱼链接诱导下载并挂载 `Launcher.dmg` -> 引导用户绕过 Gatekeeper 启动内部 `Launcher` -> 弹出高仿系统密码弹窗骗取开机密码并打包外传钥匙串与钱包。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 自动解包挂载扫描未知来源小体积 `.dmg` 内嵌未公证可执行体/脚本；`HSDR` 在挂卷进程弹出 `osascript` 密码框或批量访问浏览器/Keychain 路径时强阻断。
