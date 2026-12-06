---
title: "macOS 2026-12 AMOS 5.15 MB Base64 膨胀窃密 Mach-O（dscl 密码验真 + TCC/curl/zsh 全套原语实样）"
type: sample-analysis
track: "密码框诱导"
platform: "macOS"
family: "AMOS-Base64Padded-MachO"
sha256: "76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f"
first_seen: "2026-12-06"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\76ead2b7aeae0c38\76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f.macho"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f.zip"
parent_page: "[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md"
attack_surface: ["macOS-MachO-Stealer", "macOS-Keychain-Credential-Theft", "macOS-TCC-Privacy-Access"]
coercion_mechanisms: ["fake-macos-installer-password-modal"]
evasion_techniques: ["515mb-high-entropy-base64-payload-padding", "dscl-live-password-verification"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# macOS 2026-12 AMOS 5.15 MB Base64 膨胀窃密 Mach-O（dscl 密码验真 + TCC/curl/zsh 全套原语实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f` |
| **归档 SHA-256（MalwareBazaar）** | `76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f` |
| **原始文件名 / 类型** | `macho_76ead2b7aeae.bin` / `macho`（`5,153,328` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `macOS` / `AMOS-Base64Padded-MachO` |
| **首次捕获日期 / 情报标签** | `2026-12-06` / `AMOS, ClickFix, Foxveil, Mach-O, macho, macOS` |
| **本地解包实样路径** | [76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/76ead2b7aeae0c38/76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\76ead2b7aeae0c38\76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f.macho`) |
| **本地原始加密归档路径** | [76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f.zip`) |
| **挂载父页面** | [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |

## 2. 实样深度逆向摘要

2026-12-06 实时捕获的 5.15 MB **`AMOS` macOS 膨胀型 Mach-O 窃密变种**（`macho_76ead2b7aeae.bin`）。相较 184–723 KB 的极简全加密 C++ 分支，本条活跃于 2026 年 12 月初的 `AMOS` 产线采用超大体积随机高熵 Base64 数据块（5,153,328 字节）实施哈希变异与体积膨胀，同时完整保留 `dscl`（实时校验受害者输入的开机密码真伪）、`tcc`、`curl`、`bash` 与 `zsh` 核心窃密接口。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`macho` / `5,153,328` 字节
- **文件头魔数**：`0xcafebabe`
- 多形态并存产线实证：与同日 4.95 MB 变种（`1dccd851`）共同证实 `AMOS` 通过动态注入数百 KB 独立 Base64 噪声块实现“一机一哈希”绕过简单哈希黑名单。

## 4. 真实诱导与攻击链还原

经假破解软件或 ClickFix 终端粘贴落地 -> 弹假密码框经 `dscl` 验真 -> 搜刮 macOS 钥匙串、浏览器凭据、Apple Notes 与钱包并经 `curl` 外传。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对未公证 MB 级 Mach-O 含巨量高熵 Base64 填充段 + `dscl` + `tcc` + `curl` 静态判黑；`HSDR` 在未签名二进制调用 `dscl` 校验本地密码或访问钥匙串时强阻断。
