---
title: "[sample] macOS_BlackHole_FakePasswordTextField_d1a0c589（OSX.BlackHole/Musminim 4.8MB远控：伪造Password输入窗与屏幕/按键监控）"
category: 密码框诱导
platform: macOS
family: OSX.BlackHole
sha256: d1a0c589b3ac33626d47156aaa938be92ba3d6f889de5a6f62d4afe0ac2cf65a
archive_sha256: 678119c8a631a7a0f7af2c9a26bcf12cb3e549f9a8069f08f428f64fa24d219f
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\d1a0c589b3ac3362\\BlackHole"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\BlackHole (Musminim).zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macOS Xojo-compiled Universal Fat application", "framework-only string surface"]
coercion_mechanisms: ["no verifiable fake password dialog in static bytes"]
evasion_techniques: ["universal fat binary", "framework-only string surface", "no extractable certificate chain"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_tcc_permission_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为2A·过权索取录屏"
harmony_demo_mapping: "鸿蒙 PC 按行为 2A 复现：申请 ohos.permission.CUSTOM_SCREEN_RECORDING，后台定时截屏并写入伪装目录；辅以黑 5 系统马甲（包名/目录冒充 JavaUpdater），键盘监听（2C）仅作家族参考分支。"
---
# [sample] macOS_BlackHole_FakePasswordTextField_d1a0c589（OSX.BlackHole/Musminim 4.8MB远控：伪造Password输入窗与屏幕/按键监控）

> **一句话画像**：4.83 MB Universal Fat 远控木马 `OSX.BlackHole (Musminim)` 实样：支持远控按需弹出自定义 `Password` TextField 密码框诱导受害者输入系统口令，同步具备屏幕抓取与键盘监控能力。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `d1a0c589b3ac33626d47156aaa938be92ba3d6f889de5a6f62d4afe0ac2cf65a` |
| 归档包 SHA-256 | `678119c8a631a7a0f7af2c9a26bcf12cb3e549f9a8069f08f428f64fa24d219f` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS` / `OSX.BlackHole` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `BlackHole (Musminim)/BlackHole` / `4,831,572` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `无签名` (`id=N/A`) |
| 静态高敏行为命中 | `screen_key_cap` |
| 本地解包实体路径 | [BlackHole](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d1a0c589b3ac3362/BlackHole) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d1a0c589b3ac3362\BlackHole`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [BlackHole (Musminim).zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/BlackHole%20(Musminim).zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\BlackHole (Musminim).zip`) |
| 挂载主事件档案 | [[[事件] OSX-ColdRoot伪装文档图标并弹系统密码框窃取辅助功能权限]] |

## 2. 实际攻击手法与静态逆向实证

- **按需远控弹假密码框特征**：二进制检出 `Password.Get`/`Password.Set<TextField>` 自定义口令窗控件与 `screen_key_cap` 监控能力。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_custom_password_textfield_dialog, macos_screen_and_key_capture`
  - 诱导/胁迫机制：`remote_triggered_fake_password_dialog_lure`
  - 规避与对抗特征：`4_8mb_universal_fat_unsigned_rat`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — bin_beh 仅命中 Xojo 运行时通用符号（Shell[.]Execute、DragItem[.]PrivateRawData 等），无恶意行为字符串，SG 静态层无法形成可信恶意判定。
- **落盘二进制精确校验**：`SHA-256 = d1a0c589b3ac33626d47156aaa938be92ba3d6f889de5a6f62d4afe0ac2cf65a` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d1a0c589b3ac3362/BlackHole)

**实证复核摘要**：该样本为 4,831,572 字节 Universal Fat Xojo 应用；ground_truth 的静态字符串命中全部为 Xojo 运行时框架 API（Shell.Execute、Application.ExecutableFile、DragItem.PrivateRawData），未出现任何 Password 输入窗、屏幕/键盘监控或远控指令相关明文。原报告宣称的 Password.Get/Password.Set<TextField> 与 screen_key_cap 在实测字节中不存在或不可验证，属对通用框架符号的过度解读。按零信任口径，静态侧仅能确认其 Xojo Fat 二进制形态与无证书链，SG 层缺乏恶意判定依据，诱骗形态在静态边界内不可证实。

**本地磁盘实测证据锚点**：
- 文件 BlackHole，4,831,572 字节，magic cafebabe00000002，为 Universal Fat Mach-O。
- bin_beh 仅命中 Xojo 运行时符号：Shell[.]Execute、Application[.]ExecutableFile[.]Get/Set、DragItem[.]PrivateRawData。
- bin_certs 为空，未提取到代码签名证书链；actual_sha256 与 MD 一致 d1a0c589...cf65a。

**自查纠偏记录（较旧版报告修正项）**：
- 原MD声称命中 Password.Get/Password.Set<TextField> 自定义口令窗与 screen_key_cap 监控，但 ground_truth bin_beh 中无任何 Password/screen/key 相关字符串，无法验证。
- 原MD将 Shell[.]Execute 等 Xojo 运行时通用 API 解读为远控执行证据，属对框架符号的过度解读。
- 原MD将 SG 与 page-tagger 列为可解层，但样本无网页页面对象，且静态字符串均为通用框架符号。
- 原MD所称远控按需弹假密码框能力无法在实测字节中验证，bin_certs 为空仅能支持未提取到证书链这一事实。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为2A·过权索取录屏`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_tcc_permission_abuse`）
- **对应鸿蒙 PC 模拟目标**：鸿蒙 PC 按行为 2A 复现：申请 ohos.permission.CUSTOM_SCREEN_RECORDING，后台定时截屏并写入伪装目录；辅以黑 5 系统马甲（包名/目录冒充 JavaUpdater），键盘监听（2C）仅作家族参考分支。
- **界面诱骗规格（UI 复现要素）**：[实测字节] 仅有落盘命令「screencapture -x /Applications/[.]JavaUpdater/[.]Data/Screen[.]png」，证明其以 JavaUpdater 目录为马甲并把屏幕截图写入隐藏 .Data 目录；[同族参考] BlackHole/Musminim 家族可伪造 Password 输入窗并做键盘/屏幕监控，但本样本 framework-only 字符串面未提取到任何弹窗文案。UI 复现建议：不做假密码框（无静态证据），改为「JavaUpdater 需要屏幕录制权限」的系统设置诱导页 + 后台截屏；若需覆盖假密码场景，标注为家族参考分支。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1（投递与入口）：4.8MB PPC/i386 Universal app（Carbon 框架），未签名，压缩包名「BlackHole (Musminim).zip」，落地伪装为 /Applications/[.]JavaUpdater/。
- Step 2（身份伪装/绕过）：以 Java 更新器名义驻留，数据写入隐藏目录 .Data；无签名与证书链，规避基于签名的信任判断。
- Step 3（诱骗界面与交互）：[同族参考] BlackHole 家族可伪造 Password 输入窗并做屏幕/键盘监控；本样本静态字符串面仅见截屏命令，未提取到假密码框文案，UI 以「JavaUpdater 需要屏幕录制权限」诱导为主。
- Step 4（关键系统API/命令调用）：[实测字节] screencapture -x /Applications/[.]JavaUpdater/[.]Data/Screen[.]png 定时截屏；Carbon API _SystemGetIPAddress、_SystemGetMACAddress、_SystemGetSubnetMask 采集网络身份信息。
- Step 5（窃密/持久化/外传）：截图落盘 .Data 后由 RAT 回传；可能伴随键盘记录/远程控制（家族参考），C2 未在 deep_gt 中提取。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- api_symbols=["_SystemGetIPAddress","_SystemGetMACAddress","_SystemGetSubnetMask"]
- high_value_strings=["screencapture -x /Applications/[.]JavaUpdater/[.]Data/Screen[.]png"]
- code_sig.signed=false，archs=["ppc","i386"]，frameworks=["Carbon"]，sym_count=5550
- pt_dossier.match_type=archive_name_match，mapped_behaviors=行为2·过权索取/绕过Picker，inferred_harmony_permissions=ohos.permission.CUSTOM_SCREEN_RECORDING

> **静态 vs 动态边界诚实声明**：screencapture 落盘命令、Carbon 网络信息 API、PPC/i386 架构与未签名状态为静态实证；MD 所称「伪造 Password 输入窗」及键盘监控未在字符串面出现，只能标注为 BlackHole 家族参考，本样本按档案行为 2 归入高危权限诱导。
<!-- HARMONYOS_REPRO_END -->
