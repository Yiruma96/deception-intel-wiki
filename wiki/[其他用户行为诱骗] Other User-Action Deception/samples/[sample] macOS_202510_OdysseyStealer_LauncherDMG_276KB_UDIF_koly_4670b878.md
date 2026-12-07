---
title: "macOS 2025-10 OdysseyStealer 完整磁盘镜像 Launcher.dmg（276 KB UDIF koly 镜像配对全加密 C++ Launcher 实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: macOS
family: "OdysseyStealer-DMG"
sha256: 4670b878a89813d21a235ff5ecf77b65a515efeeac0ce091aab52efc953f4ebe
first_seen: "2025-10-13"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\4670b878a89813d2\\4670b878a89813d21a235ff5ecf77b65a515efeeac0ce091aab52efc953f4ebe.dmg"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\4670b878a89813d21a235ff5ecf77b65a515efeeac0ce091aab52efc953f4ebe.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["macos_udif_dmg_delivery", "opaque_inner_macho_payload"]
coercion_mechanisms: ["dmg_mount_and_launch_lure"]
evasion_techniques: ["zlib_compressed_udif_image", "opaque_inner_macho", "no_plaintext_iocs"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# macOS 2025-10 OdysseyStealer 完整磁盘镜像 Launcher.dmg（276 KB UDIF koly 镜像配对全加密 C++ Launcher 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `4670b878a89813d21a235ff5ecf77b65a515efeeac0ce091aab52efc953f4ebe` |
| **归档 SHA-256（MalwareBazaar）** | `4670b878a89813d21a235ff5ecf77b65a515efeeac0ce091aab52efc953f4ebe` |
| **原始文件名 / 类型** | `Launcher.dmg` / `dmg`（`276,703` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `macOS` / `OdysseyStealer-DMG` |
| **首次捕获日期 / 情报标签** | `2025-10-13` / `dmg, macOS, OdysseyStealer, traff1` |
| **本地解包实样路径** | [4670b878a89813d21a235ff5ecf77b65a515efeeac0ce091aab52efc953f4ebe.dmg](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/4670b878a89813d2/4670b878a89813d21a235ff5ecf77b65a515efeeac0ce091aab52efc953f4ebe.dmg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4670b878a89813d2\4670b878a89813d21a235ff5ecf77b65a515efeeac0ce091aab52efc953f4ebe.dmg`) |
| **本地原始加密归档路径** | [4670b878a89813d21a235ff5ecf77b65a515efeeac0ce091aab52efc953f4ebe.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/4670b878a89813d21a235ff5ecf77b65a515efeeac0ce091aab52efc953f4ebe.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\4670b878a89813d21a235ff5ecf77b65a515efeeac0ce091aab52efc953f4ebe.zip`) |
| **挂载父页面** | [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |

## 2. 实样深度逆向摘要

2025-10-13 同日配对捕获的 **`OdysseyStealer` 原始投递容器 `Launcher.dmg`**（276,703 字节，标准 UDIF 尾部魔数 `koly`），与第 44 波全加密 184 KB C++ Fat Mach-O `Launcher`（`eb901e83`）构成 **完整“DMG 镜像载体 → 内部全加密 Mach-O 窃密体”双层原样闭环**。整份压缩 DMG 镜像内完全无明文 AppleScript/URL 字符串，证明 2025–2026 新一代 macOS 窃密器已在容器层与二进制层实现双重静默化。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`dmg` / `276,703` 字节
- **文件头魔数**：`0x78da6360`
- 完整 DMG → Mach-O 同日配对实证：276 KB 压缩 UDIF（`koly`）精准对应同日 184 KB `OdysseyStealer Launcher`（`eb901e83`），静态字符串扫描全为空。

## 4. 真实诱导与攻击链还原

借假软件下载页或搜索广告投放 `Launcher.dmg` -> 引导受害者挂载镜像并右键打开或拖入终端绕过 Gatekeeper -> 运行内部全加密 `OdysseyStealer` 弹假密码框窃密。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对未公证紧凑 `.dmg` 内嵌无签名通用胖二进制触发预警；`HSDR` 在由 `/Volumes/` 挂载点执行的二进制尝试弹出系统密码框或遍历钥匙串/浏览器时立即拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — DMG 解包后 `plists`、`scripts`、`certs`、`urls`、`beh_hits` 全为空，3 个内层 Mach-O 无可读字符串，SG 静态层无可用特征；`page-tagger` 与 macOS DMG 交付场景无关，一并剔除。
- **落盘二进制精确校验**：`SHA-256 = 4670b878a89813d21a235ff5ecf77b65a515efeeac0ce091aab52efc953f4ebe` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4670b878a89813d2/4670b878a89813d21a235ff5ecf77b65a515efeeac0ce091aab52efc953f4ebe.dmg)

**实证复核摘要**：该样本为 276 KB 的 zlib 压缩 UDIF DMG，解包成功且解压后含 3 个 Mach-O，但 plist、脚本、证书、URL 与行为字符串均未提取到任何内容，内部载荷对静态分析不透明。原报告赋予 SG 与 page-tagger 可解层，并断言『全加密 C++ Launcher』与钥匙串窃取，均缺乏 ground_truth 支撑；DMG 本身仅能证实为启动器式容器投递。按零信任口径应改归静默窃密投递器，静态结论限于容器布局与 Mach-O 计数。

**本地磁盘实测证据锚点**：
- 实测 `4670b878…4ebe.dmg`，276,703 B，magic `78da636018054318`（zlib 压缩的 UDIF 数据块）。
- 解包 status=ok，解压后 1,255,424 B，内部 `macho_count=3`。
- `plists`、`scripts`、`certs`、`urls`、`beh_hits` 全为空，无任何明文 IOC 或行为字符串。

**自查纠偏记录（较旧版报告修正项）**：
- MD 将 SG 与 page-tagger 列为可解层，但解包结果 `plists`、`scripts`、`certs`、`urls`、`beh_hits` 全为空，无任何页面或静态行为证据支撑。
- MD 称『全加密 C++ Launcher』并给出原始名 `Launcher.dmg`；ground_truth 仅有哈希文件名，且 DMG 可正常 zlib 解包，仅能说明内层 Mach-O 无明文可提取，无法证实加密算法与 C++ 实现。
- MD 声称 macOS 钥匙串凭证窃取，但 ground_truth 未提取到任何相关字符串、证书或行为命中。
<!-- CLAUDE_AUDIT_END -->
