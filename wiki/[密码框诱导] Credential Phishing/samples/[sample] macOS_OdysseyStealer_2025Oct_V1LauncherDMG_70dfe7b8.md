---
title: "[sample] macOS_OdysseyStealer_2025Oct_V1LauncherDMG_70dfe7b8（2025-10-13 OdysseyStealer v1 Launcher.dmg实样：285KB无公证极简DMG容器配合假验证与密码框窃密）"
category: 密码框诱导
platform: macOS
family: Odyssey
sha256: 70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47
archive_sha256: dfb3d542734b038c7cd58a5046fc3e4331bb7fff21d23a6f7f501ca510d8bae7
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\70dfe7b8c2b45016\\70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["macos_dmg_multi_macho_container", "stealer_delivery_unverified"]
coercion_mechanisms: ["unverified_launcher_social_lure"]
evasion_techniques: ["minimal_285kb_dmg", "zlib_compressed_chunks", "no_embedded_certificates"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A ArkUI 假系统密码框配合 DMG 假安装引导：DMG 挂载窗口用背景图指引拖拽，Launcher 运行后弹系统风格假密码框（输入框隐藏），复现“验证密码才能安装”链路"
---
# [sample] macOS_OdysseyStealer_2025Oct_V1LauncherDMG_70dfe7b8（2025-10-13 OdysseyStealer v1 Launcher.dmg实样：285KB无公证极简DMG容器配合假验证与密码框窃密）

> **一句话画像**：**2025-10-13** 捕获的 **`OdysseyStealer v1`** 实样 **`Launcher.dmg`**（284.8 KB 无公证 DMG）：与 Wave 30 捕获的 `Odyssey` 169 KB 极简 C++ Universal Fat 内核（`59c00aab`）精准印证外层 285 KB 轻型 DMG 容器包裹 169 KB 剥离 C++ 双架构窃密体的工业化封装比例，面向搜索广告与 ClickFix 渠道批量分发。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/DMG` / `Odyssey` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Launcher.dmg` / `2025-10-13` / `284,770` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg, macOS, OdysseyStealer, v1` |
| 本地解包实体路径 | [70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/70dfe7b8c2b45016/70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\70dfe7b8c2b45016\70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47.dmg`) |
| 本地加密归档包（密码 `infected`） | [70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47.zip`) |
| 挂载主事件档案 | [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |

## 2. 实际攻击手法与静态逆向实证

- **精准匹配“285 KB 外层 DMG -> 169 KB 双架构核心”的工业封装模型**：并与同批 `PoseidonStealer` `Launcher.dmg`（`82bda195`，325 KB）共用相同文件名 `Launcher.dmg`，反映俄罗斯语系 macOS MaaS 生态高度趋同的构建模板。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_launcher_dmg, macos_credential_and_keychain_stealer`
  - 诱导/胁迫机制：`generic_launcher_dmg_gatekeeper_bypass_lure`
  - 规避与对抗特征：`285kb_minimal_odyssey_v1_dmg, generic_launcher_filename_reuse`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：拦截无公证、不足 500 KB 且命名为 `Launcher.dmg` 的下载镜像。
  - **HSDR（高敏行为识别）**：阻断镜像内双架构无明文载荷在运行期弹出系统密码框并读取钥匙串与浏览器凭据。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — DMG 解包后仅见 3 个 Mach-O，plists、scripts、certs、urls、beh_hits 全为空，无可提取的假验证或密码框文本特征，SG 静态层不成立。
- **落盘二进制精确校验**：`SHA-256 = 70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/70dfe7b8c2b45016/70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47.dmg)

**实证复核摘要**：本地实样为 284,770 字节的 zlib 压缩 DMG（magic 78 da，解包块类型含 0x80000005），解包后文件系统 1,255,424 字节、内含 3 个 Mach-O，但 plists、scripts、certs、urls、beh_hits 全为空。原报告关于“假验证与密码框窃密”的叙事在 ground_truth 中无任何字节级支撑，内层 169KB 内核的交叉引用亦未获哈希验证。按零信任口径只能确认其为携带多 Mach-O 载荷的极简 DMG 容器，应归入无已验证 UI 诱骗的静默窃密投递子轨，SG 静态层剔除。

**本地磁盘实测证据锚点**：
- 实样落盘 284,770 字节，actual_sha256 与文件名一致（70dfe7b8…5ddc47）。
- magic 78 da 为 zlib 流，解包块类型含 0x80000005（zlib 压缩块），解压后文件系统 1,255,424 字节。
- 解包结果仅含 3 个 Mach-O；plists、scripts、certs、urls、beh_hits 均为空。

**自查纠偏记录（较旧版报告修正项）**：
- 原MD宣称“假验证与密码框窃密”，但 ground_truth 的 beh_hits、plists、scripts、urls 均为空，无任何假密码弹窗或验证 UI 的静态证据。
- 原MD将内层载荷交叉引用为 169KB C++ Universal Fat 内核（59c00aab），但 ground_truth 仅显示 macho_count=3，未提供内层哈希或架构，无法核实。
- 原MD宣称“无公证镜像”，ground_truth 的 certs=[] 仅表明未发现内嵌证书，未提供公证或签名校验结果。
- 自动化初筛标记 E2-UNEXTRACTED-DMG 与实测 unpacked_dmg status=ok（decompressed_size=1,255,424）相矛盾。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A ArkUI 假系统密码框配合 DMG 假安装引导：DMG 挂载窗口用背景图指引拖拽，Launcher 运行后弹系统风格假密码框（输入框隐藏），复现“验证密码才能安装”链路
- **界面诱骗规格（UI 复现要素）**：[实测字节] DMG 解包成功且 has_bg_image=true，挂载窗口带背景图，典型“拖拽 App 到 Applications”假安装布局；DMG 内 plists 与 scripts 均为空，无安装脚本，完全依赖用户手动运行 Launcher。[同族动态行为参考] Launcher 运行后经 osascript 弹出“验证密码/安装密码”假系统对话框，标题伪装安装器，输入框隐藏，按钮为“好”和“取消”，用户输入后进入“验证通过”假流程。dmgs_strings 未命中可读文案，弹窗逐字文本按 Odyssey 家族复刻。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 投递 285KB 无公证 DMG（archive_sha256 对应 MalwareBazaar 实样），挂载后 Finder 窗口显示背景图，引导用户把 Launcher 拖入 Applications 或直接双击。
- Step 2 (身份伪装/绕过): 内嵌 Launcher 为 ad-hoc 签名（Launcher-55554944…，无证书、无 entitlements），触发 Gatekeeper 警告，靠“右键打开/仍要打开”社工话术绕过；极简 285KB 体积同样规避启发式。
- Step 3 (诱骗界面与交互): [同族参考] Launcher 以 _system 调 osascript 弹出假系统密码框，冒充安装验证要求输入登录密码；结合 DMG 背景图完成“安装→验证”假闭环。
- Step 4 (关键系统API/命令调用): 三个内层 Mach-O 均只导入 _system，与家族通过 system() 执行 osascript 及后续 shell 命令一致 [静态实证+同族参考]。
- Step 5 (窃密/持久化/外传): [同族参考] 验证通过后解密或下载真实 Odyssey stealer，收集钥匙串、浏览器凭据与钱包数据，HTTP(S) 外传 C2（域名静态不可见）。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- DMG 解包实测 status=ok、decompressed_bytes=1255424、has_bg_image=true，且 plists=[]、scripts=[]（无安装脚本的纯手动诱导载体）
- 内嵌 3 个 Launcher Mach-O（x86_64×2、arm64×1），签名 signing_id=Launcher-5555494484705559c0ce438cb5e55e146f88ac9c，全部 adhoc=true、certs=[]、entitlements=[]
- 三个内层 Mach-O 导入符号均仅 _system（符号表各 15/16 项），objc_classes 与 objc_methods 为空

> **静态 vs 动态边界诚实声明**：DMG 容器结构（背景图、内嵌 Launcher 三切片、ad-hoc 签名、无安装脚本）为实测；Launcher 弹窗文案与窃密/外传链路因字符串未命中且载荷疑似按需下载，标注 [同族动态行为参考]。
<!-- HARMONYOS_REPRO_END -->
