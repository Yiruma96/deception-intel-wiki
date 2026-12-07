---
title: "[sample] macOS_MacInstaller_FakeSoftwareDMG_6e22a1d9（MacInstaller伪造通用Mac安装器DMG实样：431KB轻量无签名镜像诱导挂载执行与捆绑提权）"
category: 高危权限诱导
platform: macOS
family: MacInstaller
sha256: 6e22a1d9f931ac1c026f5ac953d88e84f507a9ca51dfd089f4f2539ce4369cb8
archive_sha256: 3a3679b5426254839432512bd23d1dfda1cbd66590d46b747b0b0052c34488fc
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\6e22a1d9f931ac1c\\MacInstaller.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\MacInstaller.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_signed_dropper_dmg", "bundled_downloader_app"]
coercion_mechanisms: ["unverified_fake_installer_lure"]
evasion_techniques: ["developer_id_signing", "nsapplescript_automation", "sandbox_entitlements"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_stealth_system_masquerade
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为5·系统马甲/隐身延迟突袭"
harmony_demo_mapping: "黑5：侧载 DMG 内 macLauncher 以 mdm. 前缀冒充 MDM/系统管理组件并借 Developer ID 签名建立信任，同包内置 LSUIElement 无界面下载器（对应鸿蒙无入口 ExtensionAbility/后台任务）延迟下发载荷，演示系统马甲+隐身突袭"
---
# [sample] macOS_MacInstaller_FakeSoftwareDMG_6e22a1d9（MacInstaller伪造通用Mac安装器DMG实样：431KB轻量无签名镜像诱导挂载执行与捆绑提权）

> **一句话画像**：轻量型 macOS 假安装器家族 **`MacInstaller`** 实样 `MacInstaller.dmg`（430.9 KB 无签名 DMG）：采用超小体积外壳仅承载精简安装向导界面，待目标挂载并授权管理员权限后再从远端动态下发并静默安装广告木马或浏览器劫持载荷，与 `InstallCore`（1.79 MB）共同印证“小壳动态下发”规避传统静态病毒库查杀的工业化套路。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `6e22a1d9f931ac1c026f5ac953d88e84f507a9ca51dfd089f4f2539ce4369cb8` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `MacInstaller` |
| 样本来源池 | `ObjectiveSee_Local`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `MacInstaller/MacInstaller.dmg` / `DMG` / `430,917` 字节 |
| 代码签名链 / CodeSign ID | `无代码签名` / `N/A` |
| 编译器与运行时 / 静态行为命中 | `binary_or_archive` / `packed_or_container_payload` |
| 本地解包实体路径 | [MacInstaller.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6e22a1d9f931ac1c/MacInstaller.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6e22a1d9f931ac1c\MacInstaller.dmg`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [MacInstaller.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/MacInstaller.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\MacInstaller.zip`) |
| 挂载主事件档案 | [[[事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案]] |

## 2. 实际攻击手法与静态逆向实证

- **超轻量 431 KB 假安装器指纹**：将真实恶意载荷全部后置至授权后的云端下发阶段，使落盘 DMG 本身保持极低体积与低静态特征密度。
- **通用安装器命名泛化伪装**：以 `MacInstaller` 中性命名适配任意搜索下载跳转落地页。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_installer_dmg, macos_admin_privilege_prompt_abuse`
  - 诱导/胁迫机制：`generic_mac_installer_wizard_lure`
  - 规避与对抗特征：`compact_431kb_unsigned_dmg_stager, dynamic_stage2_bundle_delivery`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：对下载来源的极小体积（`< 1 MB`）无公证通用命名 DMG 安装器施加高危预审。
  - **HSDR（高敏行为识别）**：阻断挂载镜像内无签名向导获取管理员密码后从非软件官网域静默拉取并安装额外载荷。
  - **3B-Agent**：结合下载页语境识破伪装下载按钮导流的假通用安装器。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — DMG 已成功解包并提取出 Downloader[.]app、NSAppleScript、沙盒 read-write 权限等明文行为串，SG 静态层具备可验证输入，但必须以实测签名事实改写原结论。
- **落盘二进制精确校验**：`SHA-256 = 6e22a1d9f931ac1c026f5ac953d88e84f507a9ca51dfd089f4f2539ce4369cb8` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6e22a1d9f931ac1c/MacInstaller.dmg)

**实证复核摘要**：DMG 解包成功（解压体积 1,333,248 字节），内含 mdm.macLauncher 与 osxdl.Downloader 双 bundle（macho_count=2），并检出两张 Developer ID Application 证书，直接推翻原 MD 的“无代码签名”结论。行为串含 Downloader[.]app、ZIGGY_MA[.]APP、NSAppleScript 与 com[.]apple[.]app-sandbox[.]read-write 权限条目，符合经签名伪装的下载器型投放包特征。所谓“远端静默安装广告木马”仍属对下游载荷的推断，ground_truth 未提供对应下载 URL 或落地载荷，需在改写时明确标注证据边界。

**本地磁盘实测证据锚点**：
- DMG 解包成功，解压体积 1,333,248 字节，含 macLauncher 与 Downloader 两个 bundle，macho_count=2。
- 证书链检出 Developer ID Application: Walt Yark (B9452892K5) 与 May Cohen (389QLFJ9GP)。
- 行为串含 Downloader[.]app、ZIGGY_MA[.]APP、NSAppleScript 及 com[.]apple[.]app-sandbox[.]read-write 权限条目。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 称“无代码签名 / N/A”，实测解包 certs 含两张 Developer ID Application 证书（Walt Yark B9452892K5、May Cohen 389QLFJ9GP），签名结论被直接推翻。
- 原 MD 的“从远端动态下发并静默安装广告木马或浏览器劫持载荷”在 ground_truth 中无对应下载 URL 或落地载荷，仅有 Downloader[.]app/NSAppleScript/沙盒权限串。
- 原 MD 未记录解包后存在 mdm.macLauncher 与 osxdl.Downloader 双 bundle（macho_count=2）的结构事实。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为5·系统马甲/隐身延迟突袭`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_stealth_system_masquerade`）
- **对应鸿蒙 PC 模拟目标**：黑5：侧载 DMG 内 macLauncher 以 mdm. 前缀冒充 MDM/系统管理组件并借 Developer ID 签名建立信任，同包内置 LSUIElement 无界面下载器（对应鸿蒙无入口 ExtensionAbility/后台任务）延迟下发载荷，演示系统马甲+隐身突袭
- **界面诱骗规格（UI 复现要素）**：窗口载体：DMG 挂载后的 Finder 安装窗口，含定制背景图（has_bg_image=true）与单个 macLauncher 应用图标 [实测字节]。bundle_id 采用 mdm. 前缀冒充 MDM 管理组件，签名显示 Developer ID Application: Walt Yark (B9452892K5) 以增强可信度 [实测字节]；背景图文与按钮逐字文案静态未解出（scripts=[]、无明文 UI 字符串），按常见假安装器「拖拽到 Applications / 双击安装」样式复现 [同族参考]。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 431KB DMG（解压 1,333,248 字节），内含定制背景图与两个应用 bundle，挂载即呈现安装器窗口 [实测字节]
- Step 2 (身份伪装/绕过): 外层 bundle_id=mdm.macLauncher 冒充 MDM/系统管理工具，内层 Mach-O 由 Developer ID Application: Walt Yark (B9452892K5) 签名，可正常通过 Gatekeeper [实测字节]
- Step 3 (诱骗界面与交互): DMG 背景图文引导用户双击/拖拽 macLauncher，应用内以 AppleScript 静默执行后续动作，DMG 内无安装脚本 [实测字节+同族参考]
- Step 4 (关键系统API/命令调用): _OBJC_CLASS_$_NSAppleScript 与 executeAndReturnError: 执行 AppleScript，可承载 do shell script 提权/下发命令（具体脚本静态未解出）[实测字节+同族参考]
- Step 5 (窃密/持久化/外传): 同包 osxdl.Downloader（LSUIElement=true）作为无界面后台下载器运行并拉取下一阶段载荷；静态未见真实 C2（URL 均为 chart.googleapis/clang.llvm.org 等库文档地址）[实测字节+同族参考]

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- DMG 内 Info.plist：bundle_id=mdm.macLauncher（executable macLauncher，LSUIElement=false）与 bundle_id=osxdl.Downloader（LSUIElement=true 隐藏下载器）
- 内层 Mach-O 签名 signing_id=mdm.macLauncher，证书为 Developer ID Application: Walt Yark (B9452892K5)，signed=true 且 entitlements 为空
- 导入 _OBJC_CLASS_$_NSAppleScript，ObjC 方法含 executeAndReturnError:（AppleScript 自动化执行）
- DMG status=ok、has_bg_image=true、decompressed_bytes=1333248、scripts=[]（纯应用形态、无安装脚本）

> **静态 vs 动态边界诚实声明**：DMG 结构、双 bundle/LSUIElement、Developer ID 证书与 NSAppleScript 导入为静态实证；AppleScript 具体内容、下载地址与持久化链未见明文（无 C2 URL、scripts 为空），延迟下发链按下发器同族行为标注。
<!-- HARMONYOS_REPRO_END -->
