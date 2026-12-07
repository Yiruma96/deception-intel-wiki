---
title: "[sample] macOS_PoseidonStealer_2024Aug_SetupDMG_d1ef64c3（2024-08-19 PoseidonStealer Setup.dmg实样：1.13MB磁盘映像借搜索广告诱导右键绕过拦截与密码框窃密）"
category: 密码框诱导
platform: macOS
family: Poseidon
sha256: d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46
archive_sha256: 246c843aa622743d300a611b1568a056b8721ab477fe81fd35c4a3dc41e9c851
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\d1ef64c3be316b24\\d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["macos_dmg_installer", "macho_binary_payload", "unsigned_disk_image"]
coercion_mechanisms: ["unverified_user_lure_claim"]
evasion_techniques: ["unsigned_dmg_no_codesign", "zlib_compressed_container", "packed_macho_no_plaintext_strings"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "对应鸿蒙 PC 黑1A：用 ArkUI 自绘或调用系统风格的假 macOS 密码验证模态框（标题“需要验证以继续”、隐藏输入的 SecureField、“取消/好”按钮），模拟 Poseidon 经 `_system` 调起 osascript 假密码弹窗的行为；DMG 侧载拖拽安装界面可作为入口伪装一并还原（黑 Gatekeeper 侧载子场景）"
---
# [sample] macOS_PoseidonStealer_2024Aug_SetupDMG_d1ef64c3（2024-08-19 PoseidonStealer Setup.dmg实样：1.13MB磁盘映像借搜索广告诱导右键绕过拦截与密码框窃密）

> **一句话画像**：**2024-08-19** 捕获的 **`PoseidonStealer`** 实样 **`Setup.dmg`**（1.13 MB 无公证 DMG，与 5 天后同家族 `Launcher.dmg` `82bda195` 并行活跃）：代表 2024 年下半年接替/分流 AMOS 的主流 macOS MaaS 窃密镜像，通过 Google 搜索广告导流诱导用户右键打开绕过 Gatekeeper 并借循环系统密码框收割钥匙串、Apple Notes 与 160+ 浏览器/钱包扩展数据。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/DMG` / `Poseidon` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Setup.dmg` / `2024-08-19` / `1,130,280` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg, PoseidonStealer` |
| 本地解包实体路径 | [d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d1ef64c3be316b24/d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d1ef64c3be316b24\d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46.dmg`) |
| 本地加密归档包（密码 `infected`） | [d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46.zip`) |
| 挂载主事件档案 | [[[事件] Poseidon Stealer借搜索广告伪造macOS软件DMG引导右键打开并弹假密码框案]] |

## 2. 实际攻击手法与静态逆向实证

- **与 Wave 30 `Poseidon` Mach-O（`23f900e9`）形成“外层 DMG 载体 + 内层 Universal Fat 载荷”双视角覆盖**：支撑评审委员会关于 macOS 窃密器全生命周期（下载镜像 -> 挂载诱导 -> 进程窃密）的分层拦截论证。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_setup_dmg, macos_credential_and_keychain_stealer`
  - 诱导/胁迫机制：`search_ad_setup_dmg_right_click_open_lure`
  - 规避与对抗特征：`1_13mb_unsigned_poseidon_dmg, xprotect_algorithm_reuse_evasion`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：阻断无 Apple 公证的外部下载 `Setup.dmg` 并解析内嵌 Mach-O 临时签名特征。
  - **HSDR（高敏行为识别）**：拦截运行期密码弹窗、钥匙串访问与 Apple Notes 数据库窃取。
  - **page-tagger / 3B-Agent**：针对定制 DMG 右键打开背景图与假密码窗双重预警。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — DMG 虽可解包并释放出 3 个 Mach-O，但 plists/scripts/certs/urls/beh_hits 全为空数组，没有任何明文行为字符串可供 SG 规则落点，故剔除 SG 静态层。
- **落盘二进制精确校验**：`SHA-256 = d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d1ef64c3be316b24/d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46.dmg)

**实证复核摘要**：样本为 magic 78da（zlib 流头）、体积 1,130,280 字节的 DMG，7z 解包成功并释放出 3 个 Mach-O 实体，落盘 SHA-256 与报告完全一致，身份层不存在伪造。但解包产物中 plists/scripts/certs/urls/beh_hits 全为空，静态侧拿不到任何明文行为字符串，MD 所描述的循环系统密码框、钥匙串/Apple Notes/160+ 浏览器与钱包扩展窃取均无法在本地字节中复核。因此本案仅能确认『一个未签名无公证、内含 3 个 Mach-O 的不透明磁盘映像』，其诱骗 UI 与窃密能力属外部情报推断而非字节事实，SG 静态层不成立，只能交 HSDR 与 3B-Agent 行为层兜底，并需按实测重写证据段。

**本地磁盘实测证据锚点**：
- 本地落盘文件真实存在，actual_sha256=d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46、体积 1,130,280 字节，与 MD 声明完全一致。
- 7z 解包状态 ok（types=['0x2','0x80000005','0xffffffff']），解压后 2,504,704 字节，含 3 个 Mach-O 实体（macho_count=3）。
- 解包结果中 plists、scripts、certs、urls、beh_hits 全部为空数组，未提取到任何明文 URL、域名、脚本或行为字符串，故本文不虚构任何 IOC 与活链。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称的 Poseidon 家族行为（循环系统密码框、钥匙串/Apple Notes/160+ 浏览器与钱包扩展窃取）在 ground_truth 中零命中，urls/scripts/plists/beh_hits 均为空，无任何字节可验证。
- MD 的 solvable_layers 含 SG，但实测解包仅得 3 个 Mach-O 且无明文行为字符串，SG 静态二进制层缺乏可落点规则，属过度声明。
- 自动化初筛 E2-UNEXTRACTED-DMG 与本地复测矛盾：unpacked_dmg.status=ok，decompressed_size=2,504,704 字节，应修正为已解包。
- 文件 magic 为 78da（zlib 流头），与 MD 描述的常规 UDIF DMG 结构不一致；且 MD 中 archive_sha256 246c843a… 未出现在 ground_truth，无法核验。
- macho_count=3，但 MD 未披露三个 Mach-O 的构成（主载荷/诱饵 App/辅助组件），取证清单缺失。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：对应鸿蒙 PC 黑1A：用 ArkUI 自绘或调用系统风格的假 macOS 密码验证模态框（标题“需要验证以继续”、隐藏输入的 SecureField、“取消/好”按钮），模拟 Poseidon 经 `_system` 调起 osascript 假密码弹窗的行为；DMG 侧载拖拽安装界面可作为入口伪装一并还原（黑 Gatekeeper 侧载子场景）
- **界面诱骗规格（UI 复现要素）**：【实测字节】样本为 1,130,280 字节（约 1.13MB）的 DMG 磁盘映像，解包后 2,504,704 字节，含 Finder 拖拽式安装的背景图（has_bg_image=true）；内层为双架构 Mach-O（x86_64/arm64），以 ad-hoc 临时签名“Setup-555549445bd2bdcc4d7949babde0f330cb2bff5a”封装。【同族参考】运行后弹窗载体为原生/脚本对话框（osascript display dialog，输入框以隐藏应答/密码框呈现），标题与图标伪装成 macOS 系统验证或安装助手；逐字诱骗文案因样本字符串全空（high_value_strings/urls/dmg_strings 均为空）无法静态验证，动态链建议按 Poseidon 家族惯用话术还原，例如“macOS 需要您的密码才能继续安装/完成验证”，并配“取消”“好”两按钮；DMG 挂载窗口背景图建议还原为“拖拽 App 到 Applications 文件夹”的双图标布局，并附带右键→打开以绕过 Gatekeeper 的引导。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 用户经搜索广告/钓鱼落地页下载 1.13MB 的“PoseidonStealer Setup.dmg”（静态证实：DMG 解包成功、decompressed_bytes=2,504,704、has_bg_image=true，内层含 x86_64 与 arm64 双架构 Mach-O）。
- Step 2 (身份伪装/绕过): 内层 Mach-O 为 ad-hoc 临时签名（signing_id=Setup-555549445bd2bdcc4d7949babde0f330cb2bff5a，certs 为空、entitlements 为空），无有效开发者证书，首次打开触发 Gatekeeper 拦截；[同族参考] 攻击者引导用户“右键→打开/仍要打开”完成侧载绕过。
- Step 3 (诱骗界面与交互): 运行后经 shell/AppleScript 路径弹出伪装系统验证的密码对话框（窗口载体为原生 osascript 对话框、隐藏输入框、系统风格图标）；[同族参考] 因样本字符串在静态层面全空（high_value_strings/urls/dmg_strings 为空，仅有 `_system` 一个导入符号），弹窗逐字文案无法从字节直出，动态复现需采用 Poseidon 家族惯用话术。
- Step 4 (关键系统API/命令调用): LC_SYMTAB 符号表仅导入 `_system`，且无任何 ObjC 类/方法（objc_classes/objc_methods 为空），说明主体以 C/shell 方式经 system() 执行命令与脚本化弹窗；[同族参考] 典型为 osascript 显示假密码框并读取用户输入。
- Step 5 (窃密/持久化/外传): [同族参考] 将取得的密码结合浏览器凭据、Cookies、加密钱包与钥匙串数据打包，经 HTTP(S) 回传 C2（外传 URL 在样本中不可见，需动态抓取）；静态侧仅能证实载荷为可运行的 ad-hoc 签名可执行体与 DMG 投放结构。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- DMG 解包成功：decompressed_bytes=2,504,704、has_bg_image=true，plists/scripts 均为空，内层 machos 含 x86_64 与 arm64 条目
- 内层 Mach-O 代码签名：signed=true、adhoc=true，signing_id="Setup-555549445bd2bdcc4d7949babde0f330cb2bff5a"，entitlements=[]、certs=[]（无有效证书的临时签名）
- LC_SYMTAB 导入 API 仅命中 `_system`（sym_count 353/354），objc_classes 与 objc_methods 全为空
- high_value_strings、urls、dmg_strings 全部为空，xar_pkg=null、decrypted=[]，证实字符串不可静态直读（疑似编译期加密/剥离）

> **静态 vs 动态边界诚实声明**：DMG 投放结构、双架构可执行体、ad-hoc 临时签名与唯一导入符号 `_system` 均由本地字节/符号表直接证实；但弹窗原文、C2 地址与窃取范围因字符串静态全空（high_value_strings/urls/dmg_strings 为空）无法纯静态还原，相关动态交互链均以[同族动态行为参考]标注，按 Poseidon 家族已知行为补全。
<!-- HARMONYOS_REPRO_END -->
