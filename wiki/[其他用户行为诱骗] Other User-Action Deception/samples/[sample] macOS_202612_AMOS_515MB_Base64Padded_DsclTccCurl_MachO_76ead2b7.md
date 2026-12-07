---
title: "macOS 2026-12 AMOS 5.15 MB Base64 膨胀窃密 Mach-O（dscl 密码验真 + TCC/curl/zsh 全套原语实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: macOS
family: "AMOS-Base64Padded-MachO"
sha256: 76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f
first_seen: "2026-12-06"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\76ead2b7aeae0c38\\76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["macOS-MachO-stealer", "universal-binary"]
coercion_mechanisms: ["unverified-installer-lure"]
evasion_techniques: ["base64-payload-padding", "encrypted-string-table"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 5.15 MB 胖 Mach-O 主体为高熵 base64 填充/加密串，未提取到任何 UI 密码框明文，禁止盲标 SG。
- **落盘二进制精确校验**：`SHA-256 = 76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/76ead2b7aeae0c38/76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f.macho)

**实证复核摘要**：AMOS 家族胖 Mach-O 窃密体，主体字符串被高熵 base64 膨胀/加密遮蔽，仅验证到 Security 框架引用；伪造密码弹窗属 MD 推断而非字节事实，静态边界为不可读二进制。

**本地磁盘实测证据锚点**：
- magic=cafebabe 双架构胖 Mach-O，size=5,153,328 字节，printable_ratio=0.001，二进制串以 base64 高熵膨胀为主
- 可读串仅见 /System/Library/Frameworks/Security[.]framework/Versions/A/Security 等系统框架路径，无明文 C2 与密码弹窗文案

**自查纠偏记录（较旧版报告修正项）**：
- MD 标注 fake-macos-installer-password-modal 与 dscl 实时验真，但实测 15,784 条字符串绝大多数为 base64 高熵块，未见 UI 密码框或 dscl 明文，SG 结论缺乏字节支撑
<!-- CLAUDE_AUDIT_END -->
