---
title: "[sample] macOS_NightPaw_SystemEventsRename_d64e2688（2025 NightPaw后门：借osascript操控System Events篡改进程名并实施截屏键录）"
category: 高危权限诱导
platform: macOS
family: NightPaw
sha256: d64e2688344c685c4156819156bdb15630d1168314b21c919eee5540b1beb54a
archive_sha256: 0014ef3edb8e23d9e1a6fd0386ee88f35a57c9b06830ed488c29b4c13d0c5013
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\d64e2688344c685c\\7bb9b3ea882db648578ea396a9a8cec5.bin"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\NightPaw.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["appleevents_system_events_abuse", "process_name_masquerading"]
coercion_mechanisms: ["automation_permission_consent_abuse"]
evasion_techniques: ["osascript_rename_masquerade", "pid_liveness_probe"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] macOS窃密家族诱导批准AppleEvents自动化控制权限操纵备忘录与终端越权导出私密助记词及受保护文件案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] macOS窃密家族诱导批准AppleEvents自动化控制权限操纵备忘录与终端越权导出私密助记词及受保护文件案.md"
deception_subtype: macos_tcc_permission_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为2A·过权索取录屏"
harmony_demo_mapping: "黑2A：ohos.permission.CUSTOM_SCREEN_RECORDING 过权索取——先诱导用户允许屏幕录制授权，再由后台执行截屏采集；辅以进程名伪装与调试类 entitlements 持留（行为5元素）规避检测"
---
# [sample] macOS_NightPaw_SystemEventsRename_d64e2688（2025 NightPaw后门：借osascript操控System Events篡改进程名并实施截屏键录）

> **一句话画像**：2025 年 Moonlock Lab 披露的 `NightPaw` 实样（73.3 KB ad-hoc x86_64，`codesign_id=nightpaw-...`）：直接调用 `osascript -e 'tell application "System Events" to set name of first process...'` 借 AppleEvents 自动化权限在运行时篡改进程展示名隐匿自身，同步执行截屏/按键监控。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `d64e2688344c685c4156819156bdb15630d1168314b21c919eee5540b1beb54a` |
| 归档包 SHA-256 | `0014ef3edb8e23d9e1a6fd0386ee88f35a57c9b06830ed488c29b4c13d0c5013` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `NightPaw` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `NightPaw/7bb9b3ea882db648578ea396a9a8cec5.bin` / `73,360` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `Ad-Hoc 临时签名` (`id=nightpaw-55554944bc33838a92403baf8d0de86a77760c5e`) |
| 静态高敏行为命中 | `osascript, screen_or_key_capture` |
| 本地解包实体路径 | [7bb9b3ea882db648578ea396a9a8cec5.bin](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d64e2688344c685c/7bb9b3ea882db648578ea396a9a8cec5.bin) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d64e2688344c685c\7bb9b3ea882db648578ea396a9a8cec5.bin`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [NightPaw.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/NightPaw.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\NightPaw.zip`) |
| 挂载主事件档案 | [[[事件] macOS窃密家族诱导批准AppleEvents自动化控制权限操纵备忘录与终端越权导出私密助记词及受保护文件案]] |

## 2. 实际攻击手法与静态逆向实证

- **AppleEvents 进程更名隐匿实证**：二进制明文包含两条针对 `System Events` 修改前台/目标进程名称的 `osascript` 指令及 `screen_or_key_capture` 能力，证明滥用 AppleEvents 不仅用于窃密，还被用于动态 UI/进程伪装。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_appleevents_system_events_abuse, macos_screen_and_key_capture`
  - 诱导/胁迫机制：`appleevents_automation_permission_coercion`
  - 规避与对抗特征：`osascript_system_events_process_name_spoofing, compact_73kb_adhoc_x86_64_implant`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验签名链真实性（区分无签名/ad-hoc 临时签名、灰产开发者 ID 签名或伪造 `com.apple.*` Bundle ID）、Mach-O/脚本高敏 API 组合（`osascript`、`dscl`、`AXIsProcessTrusted`、`AuthorizationExecuteWithPrivileges`、`TCC.db`、`Keychain`）及打包异常（`LSUIElement=True`、`Platypus`、扩展名与魔数错配）。
  - **HSDR（高敏行为识别）**：实时关联伪系统弹窗/提权进程树、Wi-Fi 代理与根证书注入、`LaunchAgents` 驻留、钥匙串/浏览器敏感路径批量读取及外传行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合弹窗文案（假系统设置、假不兼容报错、假缓存清理、假钱包更新）与调用进程真实签名主体进行跨模态核验，在保持良性系统工具误报率 `< 1%` 的同时精准截断诱导链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — bin_beh 含明文 osascript 操控 System Events 重命名目标 PID 进程的命令行，可直接静态规则化，SG 静态层成立。
- **落盘二进制精确校验**：`SHA-256 = d64e2688344c685c4156819156bdb15630d1168314b21c919eee5540b1beb54a` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d64e2688344c685c/7bb9b3ea882db648578ea396a9a8cec5.bin)

**实证复核摘要**：本地字节为 73,360 字节 x86_64 Mach-O（magic cffaedfe07000001，CPU 类型 0x01000007），bin_beh 中明确含两条 osascript 命令，借 System Events 将指定 unix id 进程的展示名改写为任意字符串，并以 ps -p 存活探测作为前置条件，构成可静态规则化的 AppleEvents 自动化权限滥用与进程名伪装链。原 MD 关于截屏/键录的静态命中以及 nightpaw- 前缀 Ad-Hoc 签名 ID 在本地字节中均无对应证据（bin_certs 为空、bin_beh 无捕获类字符串），应在重写时降级为家族情报或直接删除。

**本地磁盘实测证据锚点**：
- magic cffaedfe07000001 为 64 位 little-endian Mach-O 头（0xfeedfacf），CPU 类型字段 0x01000007 即 x86_64，体积 73,360 字节
- bin_beh 含明文命令 osascript -e 'tell application "System Events" to set name of (first process whose unix id is %d) to "%s"' 2>/dev/null，证实其借 AppleEvents 自动化权限篡改目标进程展示名
- 同文件并行出现 ps -p %d >/dev/null 2>&1 && ... 存活探测逻辑，为重命名动作前确认目标 PID 仍然存在

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称静态命中 screen_or_key_capture 并具备截屏/键录能力，但 ground_truth 的 bin_beh 中无任何屏幕捕获、CGEventTap 或键盘事件相关字符串，该能力无法证实
- 原 MD 标注 Ad-Hoc 签名 id=nightpaw-55554944bc33838a92403baf8d0de86a77760c5e，但 bin_certs 为空数组，签名链在本地字节中不可验证
- Moonlock Lab 披露与 '2025 年'时间线属外部情报，不在 ground_truth 取证范围内，不应作为字节级结论出现
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为2A·过权索取录屏`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_tcc_permission_abuse`）
- **对应鸿蒙 PC 模拟目标**：黑2A：ohos.permission.CUSTOM_SCREEN_RECORDING 过权索取——先诱导用户允许屏幕录制授权，再由后台执行截屏采集；辅以进程名伪装与调试类 entitlements 持留（行为5元素）规避检测
- **界面诱骗规格（UI 复现要素）**：无自绘界面，诱骗载体全部为 macOS 系统原生授权弹窗[系统模板/同族动态参考]：①自动化授权——首次 osascript 操控 System Events 时弹出『<程序名> 想要控制 System Events』，按钮为『不允许/允许』[系统原生模板；osascript 调用为实测字节]；②屏幕录制 TCC——首次执行 screencapture 时弹出『<程序名> 想要录制此电脑的屏幕』，按钮为『不允许/允许』[系统原生模板；pt_dossier 映射 ohos.permission.CUSTOM_SCREEN_RECORDING]；③无品牌伪装文案与自绘诱饵，靠功能直接索取高危权限，精准复现时重点还原两项系统授权弹窗的先后顺序。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 投递 x86_64 Mach-O（73,360 字节，ncmds=17，sym_count=87），adhoc 签名 signing_id=nightpaw-55554944bc33838a92403baf8d0de86a77760c5e；入口投递方式静态不可见。
- Step 2 (身份伪装/绕过): _popen/_system 调 osascript 驱动 System Events 将进程名改成目标进程名（进程名伪装）并做 PID 存活探测；entitlements 持留 get-task-allow/debugger/allow-unsigned-executable-memory，便于调试注入与内存执行[实测]。
- Step 3 (诱骗界面与交互): 触发系统 Automation 授权（控制 System Events）与屏幕录制 TCC 授权，用户点『允许』后即获得截屏与脚本控制能力[系统原生弹窗/同族动态参考]。
- Step 4 (关键系统API/命令调用): 执行 screencapture -x -t png -C %s 2>/dev/null 全屏截屏；_collect_system_info/_generate_system_headers 采集系统信息[实测符号/字符串]。
- Step 5 (窃密/持久化/外传): 截屏 PNG 与系统信息打包外传（C2 地址静态未出现）；持久化机制未在符号中体现，需动态确认。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- signing_id=nightpaw-55554944bc33838a92403baf8d0de86a77760c5e（adhoc=true）；Entitlements 实测含 com.apple.security.cs.allow-unsigned-executable-memory / com.apple.security.cs.disable-executable-page-protection / com.apple.security.cs.allow-dyld-environment-variables / com.apple.security.get-task-allow / com.apple.security.cs.debugger
- 导入符号实测：_popen、_system、_collect_system_info、_generate_system_headers（sym_count=87）
- high_value_strings 实测：osascript 与 screencapture -x -t png -C %s 2>/dev/null
- Mach-O x86_64、ncmds=17，objc_classes/objc_methods 为空（纯 C/系统调用实现，无 Objective-C 界面代码）

> **静态 vs 动态边界诚实声明**：osascript 调用、screencapture 截屏命令、系统信息采集符号与调试类 entitlements 均由 Mach-O 符号/字符串直接证实；但具体 AppleScript 正文、被篡改的目标进程名与 C2 地址不在静态明文中，两项授权弹窗为 macOS 系统原生模板，按同族动态行为参考标注。
<!-- HARMONYOS_REPRO_END -->
