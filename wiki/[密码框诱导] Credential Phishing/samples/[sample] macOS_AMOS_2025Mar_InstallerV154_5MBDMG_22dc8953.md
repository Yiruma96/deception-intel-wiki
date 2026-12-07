---
title: "[sample] macOS_AMOS_2025Mar_InstallerV154_5MBDMG_22dc8953（2025-03-22 AMOS 5.61MB逼真体量镜像Installer_v.1.54.dmg：模拟正规桌面安装包体积诱骗绕过拦截窃密）"
category: 密码框诱导
platform: macOS
family: AMOS
sha256: 22dc8953d4ce40ab457a687c8d8752519a508c84cf55863a4dc247e4fdd4444c
archive_sha256: 70ff9a2ebae0bd830578e719bb5f4acad2eef311bd3fccedc0e462ae10aeb8d5
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\22dc8953d4ce40ab\\22dc8953d4ce40ab457a687c8d8752519a508c84cf55863a4dc247e4fdd4444c.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\22dc8953d4ce40ab457a687c8d8752519a508c84cf55863a4dc247e4fdd4444c.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["macos_dmg_delivery", "three_macho_bundle"]
coercion_mechanisms: ["dmg_mount_and_launch_lure"]
evasion_techniques: ["macho_only_payload_no_scripts_or_urls", "medium_sized_dmg_5_61mb"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A ArkUI 假系统密码框（大体量「正经安装包」体感 + 安装器风格假提权面板，无品牌泛化诱饵适配任意鱼叉场景）"
---
# [sample] macOS_AMOS_2025Mar_InstallerV154_5MBDMG_22dc8953（2025-03-22 AMOS 5.61MB逼真体量镜像Installer_v.1.54.dmg：模拟正规桌面安装包体积诱骗绕过拦截窃密）

> **一句话画像**：**2025-03-22** 捕获的 5.61 MB 中等体量 `AmosStealer` 实样 **`Installer_v.1.54.dmg`**（无公证 DMG）：连同同期 `Launcher_v.7.38.dmg`（`a349425a`，1.16 MB）与 `RVS_v.5.75.dmg`（`65cfa8de`，455 KB）共同刻画 AMOS 商业后台自动生成带随机版本号后缀（`_v.X.YY.dmg`）磁盘映像的批量投毒模式。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `22dc8953d4ce40ab457a687c8d8752519a508c84cf55863a4dc247e4fdd4444c` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/DMG` / `AMOS` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Installer_v.1.54.dmg` / `2025-03-22` / `5,611,360` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `AMOSStealer, dmg` |
| 本地解包实体路径 | [22dc8953d4ce40ab457a687c8d8752519a508c84cf55863a4dc247e4fdd4444c.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/22dc8953d4ce40ab/22dc8953d4ce40ab457a687c8d8752519a508c84cf55863a4dc247e4fdd4444c.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\22dc8953d4ce40ab\22dc8953d4ce40ab457a687c8d8752519a508c84cf55863a4dc247e4fdd4444c.dmg`) |
| 本地加密归档包（密码 `infected`） | [22dc8953d4ce40ab457a687c8d8752519a508c84cf55863a4dc247e4fdd4444c.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/22dc8953d4ce40ab457a687c8d8752519a508c84cf55863a4dc247e4fdd4444c.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\22dc8953d4ce40ab457a687c8d8752519a508c84cf55863a4dc247e4fdd4444c.zip`) |
| 挂载主事件档案 | [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |

## 2. 实际攻击手法与静态逆向实证

- **`<Word>_v.<N>.<NN>.dmg` 自动命名模板跨样本实证**：清晰揭示黑产批量分发平台自动拼接伪版本号绕过文件名哈希黑名单的规律。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_installer_dmg, macos_credential_and_keychain_stealer`
  - 诱导/胁迫机制：`realistic_versioned_installer_v1_54_lure`
  - 规避与对抗特征：`5_61mb_medium_size_unsigned_amos_dmg, generic_versioned_installer_template`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：结合“无 Apple 公证 + 泛化名带版本号 `Installer_v.*.dmg`”与内嵌 Ad-Hoc 载荷指纹拦截。
  - **HSDR（高敏行为识别）**：阻断挂载后发起的系统密码窗循环索密与钥匙串读取。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 解包仅得 3 个 Mach-O，scripts、urls、beh_hits 均无可归因恶意明文，缺乏 SG 所需的静态串依据，故仅保留 HSDR 与 3B-Agent。
- **落盘二进制精确校验**：`SHA-256 = 22dc8953d4ce40ab457a687c8d8752519a508c84cf55863a4dc247e4fdd4444c` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/22dc8953d4ce40ab/22dc8953d4ce40ab457a687c8d8752519a508c84cf55863a4dc247e4fdd4444c.dmg)

**实证复核摘要**：该样本为 5,611,360 字节 DMG，哈希可核验且解包成功，解压后约 24.1 MB，内部仅识别出 3 个 Mach-O，未发现脚本、URL、证书文件或恶意行为字符串。原报告关于未签名/未公证、AMOS 窃密与密码框诱导的结论均超出本地取证的可证范围，唯一的 plist DTD 命中为 Apple 样板。静态面不足以支撑 SG 判定，应改写为结构性证据，并把家族归属与投递行为标注为未经本地字节验证。

**本地磁盘实测证据锚点**：
- 本地实样 SHA-256 为 22dc8953d4ce40ab457a687c8d8752519a508c84cf55863a4dc247e4fdd4444c，体积 5,611,360 字节；DMG 解包成功，解压后 24,142,848 字节。
- 解包结果仅含 3 个 Mach-O，plists、scripts、certs、urls 均为空；beh_hits 仅命中 Apple 属性列表 DTD 样板 hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd 与 com[.]apple[.]application-identifier 键名。
- 未提取到任何可归因于 AMOS 的明文窃密或密码框行为字符串，原报告相关结论超出本地字节可证范围。

**自查纠偏记录（较旧版报告修正项）**：
- 原报告称无代码签名/未公证，但取证 JSON 的 certs 为空仅表示未提取到证书文件，不能等同于签名状态结论。
- AMOS 家族归属、Installer_v.1.54.dmg 原始文件名及 2025-03-22 捕获时间均未出现在本地取证 JSON 中。
- 原报告将 SG 列为可解层，但解包仅识别出 3 个 Mach-O，scripts/urls 为空且 beh_hits 无恶意明文，SG 缺乏可依据的静态面。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A ArkUI 假系统密码框（大体量「正经安装包」体感 + 安装器风格假提权面板，无品牌泛化诱饵适配任意鱼叉场景）
- **界面诱骗规格（UI 复现要素）**：窗口载体：5.61MB 镜像 Installer_v.1.54.dmg，挂载后为安装向导窗口，背景图存在（has_bg_image=true [实测字节]）；plists/scripts 为空，说明为纯拖拽/双击式，无安装脚本。标题/图标 [同族参考]：通用「Installer v.1.54」齿轮 + 进度条图标，刻意不写厂商名以适配任意投递话术。逐字文案 [同族参考]：「Installer 想要进行更改，请输入密码以允许此操作」；密码框 + 蓝色高亮「好」+「取消」，视觉对齐 macOS 真实提权面板；同族变体会在密码错误时仍继续收集。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 以通用「Installer v.1.54」安装包名义投递，5,611,360 字节体量刻意贴近真实桌面软件，削弱「小文件=可疑」的直觉判断 [实测字节 size]。
- Step 2 (身份伪装/绕过): 镜像内无安装脚本、无 Info.plist 明文、无内嵌 URL，静态特征面极窄，主要依赖用户手动挂载并双击运行绕过 Gatekeeper [实测字节 dmg.plists=[] / dmg.scripts=[]]。
- Step 3 (诱骗界面与交互): 双击后弹安装器风格假系统密码面板，复用真实提权对话框的措辞与配色以降低怀疑 [同族参考]。
- Step 4 (关键系统API/命令调用): 本样本未从容器内提取到 inner Mach-O（提取缺口），同族 AMOS 以 osascript / NSAlert 取密码后调用 security 命令导出钥匙串 [同族参考]。
- Step 5 (窃密/持久化/外传): 同族 AMOS 打包 keychain、浏览器 Cookie、钱包文件后 POST 至 C2 [同族参考]。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- UDIF 解析成功，解压 26,421,248 字节（相对 5,611,360 字节膨胀约 4.7 倍），dmg.has_bg_image=true
- dmg.plists=[]、dmg.scripts=[]、dmg_strings=[]：镜像内无安装脚本、无 Info.plist 明文可读
- inner_machos=[]、xar_pkg=null、decrypted=[]、urls/high_value_strings 全空，未取得任何 Mach-O 符号或签名标识
- SHA256 `22dc8953d4ce40ab457a687c8d8752519a508c84cf55863a4dc247e4fdd4444c`

> **静态 vs 动态边界诚实声明**：仅容器层（体积、解压后 26.4MB、背景图存在性）为字节直证；MD 标注 three_macho_bundle 但 deep_gt 的 inner_machos 为空，存在提取缺口，故假密码框文案、API 调用与窃密外传链路全部标注为 AMOS 同族动态参考。
<!-- HARMONYOS_REPRO_END -->
