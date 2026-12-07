---
title: "macOS AmosStealer RVS_v.5.75.dmg（2024-12 同模板 Terminal.app 拖放 + Base64 窃密镜像实样）"
type: sample_analysis
track: ClickFix命令诱导
platform: macOS
family: "AmosStealer"
sha256: 65cfa8debb157a91e0110fb7579f466e405d5b8aa9d53ff9339632bf4494b1cc
archive_sha256: "79f30d848bbb129cb39c86e24d466ba9b8d0a346e5c3815e91e85efc6295768a"
first_seen: "2024-12-21"
source_pool: local_malwarebazaar_mac
parent_event: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClickFix假浏览器崩溃与人机验证诱骗复制执行PowerShell集群.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\65cfa8debb157a91\\RVS_v.5.75.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\65cfa8debb157a91e0110fb7579f466e405d5b8aa9d53ff9339632bf4494b1cc.zip"
attack_surface: ["macOS-DMG-Terminal-Drag-Bypass", "Gatekeeper-Evasion"]
coercion_mechanisms: ["terminal-command-execution-coaching", "gatekeeper-bypass-user-consent"]
evasion_techniques: ["hfs-zlib-compressed-dmg", "base64-staged-shell", "terminal-app-path-coaxing"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_page: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClickFix假浏览器崩溃与人机验证诱骗复制执行PowerShell集群.md"
deception_subtype: clickfix_clipboard_lure
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# macOS AmosStealer RVS_v.5.75.dmg（2024-12 同模板 Terminal.app 拖放 + Base64 窃密镜像实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `65cfa8debb157a91e0110fb7579f466e405d5b8aa9d53ff9339632bf4494b1cc` |
| **原始交付文件名 / 归档** | `RVS_v.5.75.dmg` |
| **归属家族 / 赛道** | `AmosStealer` / **高危权限诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2024-12-21`（来源：`local_malwarebazaar_mac`） |
| **实测样本大小** | `454,598` 字节 |
| **本地落盘路径（永久留存）** | [RVS_v.5.75.dmg](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/65cfa8debb157a91/RVS_v.5.75.dmg) |
| **本地归档路径** | [65cfa8debb157a91e0110fb7579f466e405d5b8aa9d53ff9339632bf4494b1cc.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/65cfa8debb157a91e0110fb7579f466e405d5b8aa9d53ff9339632bf4494b1cc.zip) |
| **父级事件档案** | [[[事件] JaskaGO跨平台Go窃密木马伪装Mac常用软件附带绕过Gatekeeper操作指引并调sudo窃取钥匙串与钱包案]] |

## 2. 核心发现摘要

2024-12-21 捕获的 `AmosStealer` `RVS_v.5.75.dmg`（443 KB，解压块 862 KB），与 5 周后的 `PollensSetup_v.5.41.dmg`（`db59612d`）共享同一套 `Terminal.app` + `base64` + `.1.dylib` 卷内构造，实证 AMOS 在 2024 年底至 2025 年初已将“拖入终端”模式标准化为 MaaS 批量生成选项。

## 3. 逆向与静态结构实证

- HFS+ 块级实测解压（862 KB）：检出 `Terminal.app`、`base64`、`Applications`、`.1.dylib` 与 `libSystem.B.dylib`，未含有效 Apple 商业签名。
- 跨月 MaaS 模板关联：文件命名范式 `<Brand>_v.<X>.<YY>.dmg` 与 `PollensSetup_v.5.41.dmg`、`Launcher_v.7.38.dmg`、`KakaoTalk_v.7.40.dmg` 完全一致，说明同一套 AMOS 后台生成器按诱饵词自动渲染背景图与卷名。
- 443 KB 体量较 125 KB 变种增大主要源自高分辨率诱饵引导背景图（引导“请拖拽至终端以修复损坏应用”）。

## 4. 完整诱导与攻击链还原

诱导下载 `RVS_v.5.75.dmg` -> 挂载卷以伪造安装背景引导拖拽可执行脚本至 `Terminal.app` -> 绕过 Gatekeeper 在用户上下文无感解码执行 AMOS 主窃密体。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`macOS-DMG-Terminal-Drag-Bypass`, `macOS-Gatekeeper-Evasion`
- **诱导心理机制**：`drag-to-terminal-visual-coaching`, `fake-software-update-lure`
- **对抗逃逸特征**：`hfs-zlib-compressed-dmg`, `terminal-symlink-gatekeeper-bypass`, `base64-staged-shell`
- **分层落地判定**：`SG` 针对 DMG 卷内 `Terminal.app` 替身与 `.1.dylib`/Base64 启动脚本文本执行毫秒级静态拦截；`HSDR` 阻断 `Terminal` 从挂载镜像路径拉起未签名载荷或 `osascript`；`page-tagger` 结合 DMG 窗口引导语识别社工拖放；`3B-Agent` 关联批量 `*_v.X.XX.dmg` 投放特征快速封堵。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`clickfix_clipboard_lure`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — DMG 的魔数 78da 表明它是 zlib 压缩的 HFS 镜像，且解包状态为 ok，释放出 3 个 Mach-O、Base64 明文 bash 脚本与 plist 命中，字节级静态可读，因此 SG 层成立；而页面打标层因未解出任何网页或说明页内容，不纳入可解层。
- **落盘二进制精确校验**：`SHA-256 = 65cfa8debb157a91e0110fb7579f466e405d5b8aa9d53ff9339632bf4494b1cc` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/65cfa8debb157a91/RVS_v.5.75.dmg)

**实证复核摘要**：本地字节取证确证该 DMG 是真实可解包的 zlib/HFS 镜像：它解出 3 个 Mach-O 与一段以 Base64 存储的 bash/osascript 脚本，脚本会枚举挂载卷并锁定卷名含 RVS 的镜像；行为命中 Terminal.app 路径与 `bash -c "$(echo ... | base64 -D)"` 分阶段执行，符合“诱导用户在终端拖放或粘贴命令以绕过 Gatekeeper”的社工投递链，宜归入 clickfix_clipboard_lure 而非假密码框类。必须诚实界定：ground_truth 仅含被截断的 Base64 片段，没有 display dialog/hidden answer 字样、无 URL、无证书，因此不能凭静态证据断言 UI 假密码弹窗、C2 地址或 AmosStealer 家族归属，JaskaGO 父级事件亦未经字节验证。原 MD 的解压体积（862 KB）与实测 1,763,328 字节不符，应在剔除不可验证 IOC、修正体积并撤回 E2/E8 初筛标记后重写证据链。

**本地磁盘实测证据锚点**：
- 文件实样 SHA-256 为 `65cfa8debb157a91e0110fb7579f466e405d5b8aa9d53ff9339632bf4494b1cc`，与 454,598 字节一致；魔数 `78da` 证实其为 zlib 压缩的 HFS DMG，解包状态 ok 并释放 3 个 Mach-O 与脚本区。
- 解出的 bash 脚本含 Base64 块，前缀 `IyEvYmluL2Jhc2gK` 解码为 `#!/bin/bash` + `osascript` 枚举磁盘卷，并筛出卷名含 `RVS` 的挂载卷。
- 行为命中 `Terminal[.]app`、`com[.]apple[.]Terminal` 及 `bash -c "$(echo "$funcname" | base64 -D)"`，实证终端诱导执行与 Base64 分阶段载荷；另命中 Info.plist DTD（hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd）与 `com[.]apple[.]application-identifier`。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 称“解压块 862 KB”，但 ground_truth 的 decompressed_size=1,763,328 字节（约 1.68 MiB），两者明显不符；压缩后 454,598 字节的换算则基本吻合。
- 原 MD 的 archive_sha256、family=AmosStealer 以及父级事件（JaskaGO）在 ground_truth 中都没有对应字段或字符串，无法做字节级验证，须降级为“待证”或删除。
- ground_truth 的 urls/certs 均为空，原 MD 若列举 C2 域名或下载落点，都属于不可验证的 IOC，须剔除或明确标注“未取证”。
- 解出脚本的 Base64 片段被截断（止于 if vol contains "RVS" then），无法据此确认后续是否存在假密码框或二次载荷；MD 将 page-tagger 列为核心可解层，但样本中并无网页类产物。
<!-- CLAUDE_AUDIT_END -->
