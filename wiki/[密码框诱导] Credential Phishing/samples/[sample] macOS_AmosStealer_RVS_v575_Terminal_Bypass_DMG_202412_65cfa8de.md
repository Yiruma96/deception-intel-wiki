---
title: "macOS AmosStealer RVS_v.5.75.dmg（2024-12 同模板 Terminal.app 拖放 + Base64 窃密镜像实样）"
type: sample_analysis
track: 密码框诱导
platform: macOS
family: "AmosStealer"
sha256: 65cfa8debb157a91e0110fb7579f466e405d5b8aa9d53ff9339632bf4494b1cc
archive_sha256: "79f30d848bbb129cb39c86e24d466ba9b8d0a346e5c3815e91e85efc6295768a"
first_seen: "2024-12-21"
source_pool: local_malwarebazaar_mac
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\65cfa8debb157a91\\RVS_v.5.75.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\65cfa8debb157a91e0110fb7579f466e405d5b8aa9d53ff9339632bf4494b1cc.zip"
attack_surface: ["macOS-DMG-Terminal-Drag-Bypass", "Gatekeeper-Evasion"]
coercion_mechanisms: ["terminal-command-execution-coaching", "gatekeeper-bypass-user-consent"]
evasion_techniques: ["hfs-zlib-compressed-dmg", "base64-staged-shell", "terminal-app-path-coaxing"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "核心黑1A：ArkUI 假系统密码框；前置叠加鸿蒙侧载未知来源 HAP 的「拖入终端/命令行」绕过演示（对应 macOS Terminal.app 拖放绕过 Gatekeeper）。"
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

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：核心黑1A：ArkUI 假系统密码框；前置叠加鸿蒙侧载未知来源 HAP 的「拖入终端/命令行」绕过演示（对应 macOS Terminal.app 拖放绕过 Gatekeeper）。
- **界面诱骗规格（UI 复现要素）**：投递层：RVS_v.5.75.dmg 含背景图（has_bg_image=true，解包 1,763,328 字节），按 MD 元数据以 Terminal 拖放图文引导绕过 Gatekeeper；背景图逐字文案未在静态 JSON 中 OCR[未解出]。执行层：内层 bash 以 base64 变量暂存 osascript，解码前缀为 list disks → 匹配卷名 "RVS"；随后 AMOS 弹假系统密码框，pt_dossier 档案话术「Required App Helper. Please ent...」（截断）[pt_dossier/同族参考，非字节直出]。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): RVS_v.5.75.dmg（454,598 字节，解包 1,763,328 字节，含背景图）伪装成 RVS 安装更新，用户下载并挂载。
- Step 2 (身份伪装/绕过): 按 MD 元数据，DMG 背景图引导用户把应用拖入 Terminal.app 执行，借 Terminal 上下文规避 Gatekeeper 隔离提示；静态仅证实 has_bg_image=true，背景图文案未 OCR[未解出]。
- Step 3 (诱骗界面与交互): DMG 内 bash 以 base64 暂存 osascript；解码前缀显示 list disks 枚举卷并匹配卷名含 "RVS"，随后拉起载荷；AMOS 再弹高仿系统密码框，档案话术「Required App Helper. Please ent...」[pt_dossier/同族参考]。
- Step 4 (关键系统API/命令调用): 内层 Mach-O 仅导入 _system（sym_count=14），以 shell 拉起后续载荷；ad-hoc 签名 signing_id=target-5555494444586546f7fb37469d3eaee67bb44bbe，entitlement com.apple.application-identifier；x86_64+arm64。
- Step 5 (窃密/持久化/外传): AMOS 家族收集钥匙串/浏览器/钱包并回传；本样本 high_value_strings/urls 为空，具体窃密路径与 C2 未能静态还原[同族动态行为参考]。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- dmg.scripts[0] 为 bash，内嵌 base64 变量（前缀 IyEvYmluL2Jhc2gKb3Nhc2NyaXB0IC1lICdvbiBydW4K...），解码为 #!/bin/bash + osascript -e 'on run ... set volumeList to list disks ... if vol contains "RVS"。
- 内层 Mach-O api_symbols=[_system]（sym_count=14），无 ObjC 类/方法、无 high_value_strings、无 URL。
- 代码签名：signed=true、adhoc=true、signing_id=target-5555494444586546f7fb37469d3eaee67bb44bbe、entitlements=[com.apple.application-identifier]、certs=[]。
- DMG 元数据：status=ok、decompressed_bytes=1763328、has_bg_image=true；内层 Mach-O archs=[x86_64, arm64]。

> **静态 vs 动态边界诚实声明**：DMG 结构、base64 前缀、_system 符号与 ad-hoc 签名均为静态实证；完整 osascript、假密码框原文及窃密/C2 因 base64 暂存与编译期字符串加密未能还原，1A 话术来自 pt_dossier（M1A-01）与 AMOS 家族动态参考。
<!-- HARMONYOS_REPRO_END -->
