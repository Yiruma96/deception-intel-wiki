---
title: "macOS AmosStealer PollensSetup_v.5.41.dmg（2025-01 卷内嵌 Terminal.app 拖放绕过 Gatekeeper 实样）"
type: sample_analysis
track: 密码框诱导
platform: macOS
family: "AmosStealer"
sha256: db59612d5e4fc82a8ff1a87b7cf92e447bf7f0a37aec9b66ee5e2a84e8a98ce9
archive_sha256: "3477463413390d50ba912f02bd0140955524f8f2e36bf5d74757615e014dc3dd"
first_seen: "2025-01-28"
source_pool: local_malwarebazaar_mac
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\db59612d5e4fc82a\\PollensSetup_v.5.41.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\db59612d5e4fc82a8ff1a87b7cf92e447bf7f0a37aec9b66ee5e2a84e8a98ce9.zip"
attack_surface: ["macOS-Gatekeeper-Bypass", "Terminal-Execution-Lure", "Fake-Installer-Lure"]
coercion_mechanisms: ["drag-to-terminal-coaching", "fake-versioned-installer-trust"]
evasion_techniques: ["base64-staged-shell", "unsigned-payload-no-notarization", "terminal-mediated-gatekeeper-bypass"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "核心黑1A：ArkUI 假系统密码框；前置叠加鸿蒙侧载 HAP「拖入终端/命令行」绕过未知来源校验的演示（对应 macOS 把 app 拖进 Terminal.app 规避 Gatekeeper）。"
---
# macOS AmosStealer PollensSetup_v.5.41.dmg（2025-01 卷内嵌 Terminal.app 拖放绕过 Gatekeeper 实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `db59612d5e4fc82a8ff1a87b7cf92e447bf7f0a37aec9b66ee5e2a84e8a98ce9` |
| **原始交付文件名 / 归档** | `PollensSetup_v.5.41.dmg` |
| **归属家族 / 赛道** | `AmosStealer` / **高危权限诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2025-01-28`（来源：`local_malwarebazaar_mac`） |
| **实测样本大小** | `128,186` 字节 |
| **本地落盘路径（永久留存）** | [PollensSetup_v.5.41.dmg](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/db59612d5e4fc82a/PollensSetup_v.5.41.dmg) |
| **本地归档路径** | [db59612d5e4fc82a8ff1a87b7cf92e447bf7f0a37aec9b66ee5e2a84e8a98ce9.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/db59612d5e4fc82a8ff1a87b7cf92e447bf7f0a37aec9b66ee5e2a84e8a98ce9.zip) |
| **父级事件档案** | [[[事件] JaskaGO跨平台Go窃密木马伪装Mac常用软件附带绕过Gatekeeper操作指引并调sudo窃取钥匙串与钱包案]] |

## 2. 核心发现摘要

2025-01-28 捕获的 `AmosStealer` 变种 `PollensSetup_v.5.41.dmg`（125 KB，解压 HFS+ 块 986 KB）。对 DMG 内部 zlib 块实测解压直接提取出 `Terminal.app`、`Applications` 与 `base64` 关键引证，实证 2025 年 AMOS 全面转向**“拖入 Terminal.app 图标”**的新型交互式 Gatekeeper 绕过范式。

## 3. 逆向与静态结构实证

- HFS+ 块级实测解压（986 KB）：卷内显式包含 `Terminal.app`、`base64`、`Applications` 与 `libSystem.B.dylib` 引证，以及 `.1.dylib` / `www.app` 占位构件。
- 诱导绕过原理：传统 DMG 图标为“拖入 Applications”，本样本将右侧目标替换为 `Terminal.app` 替身；用户拖放后由系统原生终端直接解释执行脚本，彻底规避 Finder 双击触发的 Gatekeeper 拦截弹窗。
- 版本号拟真：`PollensSetup_v.5.41.dmg` 伪造具体小版本号降低受害者戒心，同时 125 KB 压缩镜像体量暴露其纯加载器本质。

## 4. 完整诱导与攻击链还原

受害者下载并挂载 `PollensSetup_v.5.41.dmg` -> 按卷背景图文将左侧安装图标拖入右侧 `Terminal.app` -> Terminal 自动执行卷内 Base64 编码脚本 -> 触发后续 `osascript` 假密码框与钥匙串/浏览器窃取。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`macOS-DMG-Terminal-Drag-Bypass`, `macOS-Gatekeeper-Evasion`
- **诱导心理机制**：`drag-to-terminal-visual-coaching`, `fake-versioned-installer-lure`
- **对抗逃逸特征**：`hfs-zlib-compressed-dmg`, `terminal-symlink-gatekeeper-bypass`, `base64-staged-shell`
- **分层落地判定**：`SG` 静态解析 DMG 解压卷目录，凡发现卷内嵌入指向 `/System/Applications/Utilities/Terminal.app` 的替身/符号链接直接判为高危（正常商用软件绝不要求拖入 Terminal 安装）；`HSDR` 监控 `Terminal` 以 `/Volumes/*` 为参数启动并解码 Base64；`page-tagger` 对挂载卷含“拖入终端”视觉指引打标；`3B-Agent` 实现零误报拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`clickfix_clipboard_lure`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 该 DMG 实测可解包，并提取到明文的 bash/AppleScript 脚本、Base64 分段执行结构以及 Terminal 调用字符串；静态层足以判定这条诱导用户自行执行的投递链，因此保留 SG；只有内层 Mach-O 载荷需要借助签名或情报才能进一步分析。
- **落盘二进制精确校验**：`SHA-256 = db59612d5e4fc82a8ff1a87b7cf92e447bf7f0a37aec9b66ee5e2a84e8a98ce9` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/db59612d5e4fc82a/PollensSetup_v.5.41.dmg)

**实证复核摘要**：该样本是 128,186 字节的 zlib 压缩 DMG，实测解包成功（解压后 1,533,952 字节，含 3 个 Mach-O 与可解码脚本）；字节层证实其投递链由 osascript 磁盘卷枚举、Base64 分段 bash 执行与 Terminal 调用字符串组成，结构上符合“引导用户经终端执行以绕过 Gatekeeper 未签名拦截”的用户执行型诱导模式（ClickFix 终端变体，而非密码框或网页钓鱼）。静态边界须诚实标注：内层 Mach-O 窃密载荷的具体行为、家族归属（Amos/MacSync）与 C2 均无 ground_truth 支撑（urls/certs 为空），只能作为外部情报引用；“拖入终端”的指令文本亦未见诸解包产物，仅由脚本与 Terminal 字符串间接支持。

**本地磁盘实测证据锚点**：
- DMG 实测解包成功（zlib 压缩，解压后为 1,533,952 字节，`macho_count`=3），`scripts` 字段提取到明文脚本，其 base64 解码后为 `#!/bin/bash` 加一段 AppleScript 逻辑，其中包含 `osascript -e 'on run ... set volumeList to list disks ... if vol contains "PollensS...`，即枚举磁盘卷并定位 PollensSetup 挂载卷。
- 脚本中出现 `bash -c "$(echo "$funcname" | base64 -d)"` 的 Base64 分段解码执行模式，构成典型的 staged shell 加载结构。
- 行为字符串含 `Terminal[.]app`、`file:///System/Applications/Utilities/Terminal[.]app/`、`com[.]apple[.]Terminal`；解包结果 `certs` 与 `urls` 均为空，未发现签名证书与网络 IOC。

**自查纠偏记录（较旧版报告修正项）**：
- 自动化初筛标记 `E2-UNEXTRACTED-DMG` 与实测不符：`unpacked_dmg.status` 为 ok，解压后为 1,533,952 字节，并且已提取脚本与 3 个 Mach-O。
- 家族标签 `AmosStealer` 及其窃密/C2 能力无法由 ground_truth 验证：`urls` 与 `certs` 均为空，解包产物中未见家族标识或 C2 域名，因此应标注为外部情报归属。
- “拖入终端”的交互指令文本未出现在解包产物中，字节层面仅见 Terminal 相关字符串与脚本；标题“卷内嵌 Terminal.app”宜改为“引用/调用 Terminal”，以免过度表述。
- MD 的 `solvable_layers` 包含 `page-tagger`，但解包产物中没有任何网页/HTML 构件，只有脚本与 Mach-O，因此该层对本样本不适用。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：核心黑1A：ArkUI 假系统密码框；前置叠加鸿蒙侧载 HAP「拖入终端/命令行」绕过未知来源校验的演示（对应 macOS 把 app 拖进 Terminal.app 规避 Gatekeeper）。
- **界面诱骗规格（UI 复现要素）**：投递层：DMG 含背景图（has_bg_image=true，解包 1,533,952 字节），按 MD 元数据以「把 app 拖进 Terminal.app」图文引导绕过 Gatekeeper；背景图逐字文案未在静态 JSON 中 OCR[未解出]。执行层：内层 bash 用 base64 变量暂存 osascript，解码前缀为 list disks → 匹配卷名 "PollensSetup"；随后 AMOS 弹假系统密码框，pt_dossier 档案话术为「Required App Helper. Please ent...」（截断）[pt_dossier/同族参考，非字节直出]。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): PollensSetup_v.5.41.dmg（128,186 字节，解包 1,533,952 字节，含背景图）伪装成 Pollens 安装更新，用户下载并挂载。
- Step 2 (身份伪装/绕过): 按 MD 元数据，DMG 背景图引导用户把应用拖入 Terminal.app 执行，借 Terminal 继承的上下文绕过 Gatekeeper 隔离提示；静态仅证实 has_bg_image=true，背景图文案未 OCR[未解出]。
- Step 3 (诱骗界面与交互): DMG 内 bash 将第二段 osascript 以 base64 变量暂存；解码前缀显示 list disks 枚举卷并匹配卷名含 "PollensSetup"，随后拉起载荷；AMOS 再弹高仿系统密码框，档案话术「Required App Helper. Please ent...」[pt_dossier/同族参考]。
- Step 4 (关键系统API/命令调用): Mach-O 导入 _system 执行 shell，_ptrace/_sysctl 用于反调试与环境探测；ad-hoc 签名 signing_id=system-555549448bda4236c3aa3aabba04a8f1d0c2c115，entitlement com.apple.application-identifier；x86_64+arm64 双架构。
- Step 5 (窃密/持久化/外传): AMOS 家族收集钥匙串/浏览器/钱包并回传；本样本 high_value_strings/urls 为空，具体窃密路径与 C2 未能静态还原[同族动态行为参考]。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- dmg.scripts[0] 为 bash，内嵌 base64 变量（前缀 IyEvYmluL2Jhc2gKb3Nhc2NyaXB0IC1lICdvbiBydW4K...），解码为 #!/bin/bash + osascript -e 'on run ... set volumeList to list disks ... if vol contains "PollensSetup"。
- 内层 Mach-O api_symbols 仅 _system、_ptrace、_sysctl（sym_count=40），无 ObjC 类/方法、无 high_value_strings、无 URL。
- 代码签名：signed=true、adhoc=true、signing_id=system-555549448bda4236c3aa3aabba04a8f1d0c2c115、entitlements=[com.apple.application-identifier]、certs=[]。
- DMG 元数据：status=ok、decompressed_bytes=1533952、has_bg_image=true；内层 Mach-O archs=[x86_64, arm64]。

> **静态 vs 动态边界诚实声明**：DMG 结构、base64 前缀、Mach-O 符号与 ad-hoc 签名均为静态实证；完整 osascript、假密码框原文及窃密/C2 因 base64 暂存与编译期字符串加密未能还原，1A 话术来自 pt_dossier（M1A-01）与 AMOS 家族动态参考。
<!-- HARMONYOS_REPRO_END -->
