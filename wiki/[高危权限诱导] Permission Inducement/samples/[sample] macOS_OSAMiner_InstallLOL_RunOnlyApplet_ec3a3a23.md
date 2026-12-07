---
title: "[sample] macOS_OSAMiner_InstallLOL_RunOnlyApplet_ec3a3a23（OSAMiner假英雄联盟安装器Install-LOL.app实样：仅25KB双架构Run-Only编译AppleScript逃逸源码审计）"
category: 密码框诱导
platform: macOS
family: OSAMiner
sha256: ec3a3a23177e973187283048295dac7b7e366ec9d49bdc9f20bdf645c9279cd4
archive_sha256: 4a14eca2cf6f930ad99a867e361090d9341e5fe037e36650215013a442d904d2
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\ec3a3a23177e9731\\applet"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\OSAMiner.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["run-only compiled AppleScript applet", "unsigned universal Mach-O", "fake game installer trojan"]
coercion_mechanisms: ["fake game installer lure"]
evasion_techniques: ["run-only AppleScript anti-decompile", "unsigned fat binary"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_tcc_permission_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为2B·过权索取全盘访问"
harmony_demo_mapping: "黑2B ACCESS_USER_FULL_DISK 过权索取叠加黑5 系统马甲与延迟突袭：演示假 LOL 安装器以“安装需要权限”诱导授权，随后以伪装系统组件命名开机常驻；若移植到鸿蒙 PC，对应 ohos.permission.ACCESS_USER_FULL_DISK 与后台自启伪装"
---
# [sample] macOS_OSAMiner_InstallLOL_RunOnlyApplet_ec3a3a23（OSAMiner假英雄联盟安装器Install-LOL.app实样：仅25KB双架构Run-Only编译AppleScript逃逸源码审计）

> **一句话画像**：长期肆虐中文区 Mac 游戏玩家群体的 **`OSAMiner`** 典型实样 `Install-LOL.app`（`Contents/MacOS/applet`，25 KB Universal Fat，`CFBundleIdentifier=com.apple.ScriptEditor.id.main`）：表面借热门网游《英雄联盟》Mac 插件/安装器诱骗下载运行，核心恶意逻辑全部编译为 **Run-Only（只运行不可反编译）AppleScript**，利用系统正版 `ScriptEditor` 引导壳绕过针对 Mach-O 主程序的静态查杀并在后台窃取系统密码提权驻留。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `ec3a3a23177e973187283048295dac7b7e366ec9d49bdc9f20bdf645c9279cd4` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/AppleScript` / `OSAMiner` |
| 样本来源池 | `ObjectiveSee_Local`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `OSAMiner/Install-LOL.app/Contents/MacOS/applet` / `Universal Fat` / `25,032` 字节 |
| 代码签名链 / CodeSign ID | `无代码签名` / `N/A` |
| Bundle ID / Name | `com.apple.ScriptEditor.id.main` / `main` |
| 编译器与运行时 / 静态行为命中 | `binary_or_archive` / `packed_or_container_payload` |
| 本地解包实体路径 | [applet](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ec3a3a23177e9731/applet) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ec3a3a23177e9731\applet`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [OSAMiner.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/OSAMiner.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\OSAMiner.zip`) |
| 挂载主事件档案 | [[[事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串]] |

## 2. 实际攻击手法与静态逆向实证

- **正版苹果 `applet` 壳 + Run-Only 脚本双盲区**：由于主可执行文件 `applet` 本身是系统 Script Editor 生成的标准 25 KB 通用启动器（无异常 API 导入），纯二进制查杀极易漏报，必须深度解析 `Contents/Resources/Scripts/main.scpt` 的 `FasdUAS` Run-Only 字节码或依赖运行期行为阻断。
- **中文区游戏外挂/安装器高发场景**：直击国内 Mac 玩家群体下载非官方游戏助手的高频诱骗路径。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_run_only_applescript_applet, macos_pirated_game_installer_trojan`
  - 诱导/胁迫机制：`fake_league_of_legends_installer_lure`
  - 规避与对抗特征：`run_only_compiled_applescript_anti_decompile, legitimate_apple_scripteditor_applet_stub_25kb`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：检测下载来源、无公证且 `CFBundleIdentifier` 为默认 `com.apple.ScriptEditor.id.*` 且包含 `FasdUAS` Run-Only 脚本的假游戏安装器捆绑包。
  - **HSDR（高敏行为识别）**：拦截由 `applet`/`osascript` 派生的特权密码弹窗、隐藏进程驻留及异常网络外联。
  - **3B-Agent**：针对假冒游戏安装器的伪装脚本弹窗给出风险提示。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 该样本为 Run-Only 编译 AppleScript 的 fat Mach-O，bin_beh 与 bin_certs 均为空，无明文行为字符串与签名信息可用，SG 静态层无法产出有效特征，故剔除。
- **落盘二进制精确校验**：`SHA-256 = ec3a3a23177e973187283048295dac7b7e366ec9d49bdc9f20bdf645c9279cd4` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ec3a3a23177e9731/applet)

**实证复核摘要**：本样本为 25,032 字节、魔数 `cafebabe00000002` 的双架构 Universal Fat Mach-O，SHA-256 与本地落盘一致，但无代码签名、无可提取行为字符串，属于 Run-Only 编译 AppleScript 的不透明二进制，静态侧仅能确认容器形态，无法还原脚本逻辑或任何 UI 行为。因此 [密码框诱导] 所依赖的假密码弹窗或网页登录框叙事在 ground_truth 中无字节支撑，MD 关于 CFBundleIdentifier、Install-LOL.app 路径与 ScriptEditor 引导壳的描述亦无法本地复核。结合其形态更接近借盗版游戏安装器投递的静默 AppleScript 载荷，建议改挂静默投递子赛道，并将 SG 从可解层剔除，仅保留 HSDR 与 3B-Agent 依托动态行为取证。

**本地磁盘实测证据锚点**：
- 落盘实样 25,032 字节，SHA-256 `ec3a3a23…c9279cd4` 与 ground_truth 完全一致，确认为同一文件。
- 文件头魔数 `cafebabe00000002` 表明为双架构 Universal Fat Mach-O，与 MD『双架构』表述一致。
- bin_certs 与 bin_beh 均为空：无签名链、无可提取行为字符串，Run-Only AppleScript 逻辑静态不可还原。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 仅含 Mach-O 头与哈希，未包含 Info.plist/CFBundleIdentifier、归档内路径 Install-LOL.app 等身份字段，MD 中这些描述无法在本地字节层面复核。
- ground_truth 的 bin_beh 为空，MD 所述『后台窃取系统密码 / 假密码弹窗』等行为无任何静态字节支撑，属不可验证叙事。
- MD 将 SG 列为可解层，但该 25KB Run-Only applet 无明文可解析内容，SG 实际不成立。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为2B·过权索取全盘访问`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_tcc_permission_abuse`）
- **对应鸿蒙 PC 模拟目标**：黑2B ACCESS_USER_FULL_DISK 过权索取叠加黑5 系统马甲与延迟突袭：演示假 LOL 安装器以“安装需要权限”诱导授权，随后以伪装系统组件命名开机常驻；若移植到鸿蒙 PC，对应 ohos.permission.ACCESS_USER_FULL_DISK 与后台自启伪装
- **界面诱骗规格（UI 复现要素）**：[实测字节] 样本为 Run-Only 编译 AppleScript applet（25,032 字节 Fat i386+x86_64，无签名），脚本字节码不可反编译，窗口文案无法静态读取。[同族参考+档案] 伪装成英雄联盟（LoL）安装器 Install-LOL.app，窗口呈现游戏安装进度/登录引导，以“继续安装需要管理员权限”请求真实系统密码；档案 pt_dossier（archive_name_match=OSAMiner.zip）标注 mapped_behaviors 为行为2·过权索取/绕过 Picker、行为4·设备控制级联/防撤权、行为5·系统马甲/隐身延迟，has_system_masquerade=true。演示时按游戏安装器风格复刻英文安装界面即可，逐字文案非字节直出。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 投递假英雄联盟安装器 Install-LOL.app（双架构 Fat，25KB），以游戏外挂/免费 LOL 安装为诱饵诱导双击。
- Step 2 (身份伪装/绕过): Run-Only 编译 AppleScript 使脚本字节码不可审计（LC_SYMTAB 仅 14 符号、api_symbols 为空、无签名无 entitlements），规避静态源码检测；applet 壳仅链接 CoreServices。
- Step 3 (诱骗界面与交互): [同族参考+档案] 显示假 LoL 安装流程，以“完成安装需管理员权限”触发操作系统真实管理员密码提示，用户误以为是安装所需而输入。
- Step 4 (关键系统API/命令调用): [同族参考] 借管理员权限通过 AppleScript do shell script 写入 LaunchAgents，并将任务伪装为 com.apple.* 系统命名（档案 MASQ_HIDDEN/TCC_PERM 信号），实现持久化与防撤权。
- Step 5 (窃密/持久化/外传): [同族参考] 下载 XMRig 类加密货币挖矿载荷，以伪装系统进程常驻后台挖矿（SentinelOne 报告 OSAMiner 典型链），消耗 CPU 并逃避人工排查。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- 双架构 Fat Mach-O（i386+x86_64）大小 25,032 字节，signed=false、adhoc=false、entitlements=[]（完全无代码签名）
- 链接 framework 仅 CoreServices，LC_SYMTAB 14 符号且 api_symbols=[]（Run-Only AppleScript applet 壳，脚本内容不可静态审计）
- pt_dossier 同族档案 archive_name_match=OSAMiner.zip，detected_static_signals=MASQ_HIDDEN/TCC_PERM，inferred 权限 ACCESS_USER_FULL_DISK [档案匹配，非字节直出]

> **静态 vs 动态边界诚实声明**：静态仅证实 applet 壳骨架、双架构与完全无签名；Run-Only 编译使安装界面、提权与持久化行为完全不可读，上述链路据 archive_name_match 档案与公开家族行为标注 [同族参考]，非静态字节直出。
<!-- HARMONYOS_REPRO_END -->
