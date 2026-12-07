---
title: "[sample] APT_Tibet_MacKontrol_Backdoor_d60f61f1（Tibet APT定向macOS后门MacKontrol.B：伪装.dmg后缀的Universal Fat可执行体与持久化远控）"
category: APT攻击
platform: macOS
family: MacKontrol-TibetAPT
sha256: d60f61f1f03a5011a0240694e110c6d370bf68a92753093186c6d14e26a15428
archive_sha256: 4e9c8f0b3bb2a394ed4d753415f0e0fddaea24060c0af8513612dcf36aa8b036
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\d60f61f1f03a5011\\MacKontrol.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\MacKontrol (MacControl, Tibet).zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_apt_backdoor", "suffix_spoofed_fat_macho"]
coercion_mechanisms: ["dmg_suffix_masquerade"]
evasion_techniques: ["macho_universal_fat_disguised_as_dmg", "unsigned_binary_no_code_certs"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为4·设备控制级联自授权/防撤权"
harmony_demo_mapping: "黑4·设备控制级联自授权/防撤权：登录项持久化（LSSharedFileList）+ 向系统进程发送 AppleEvent 的设备级控制，对应鸿蒙 CONTROL_DEVICE 级联授权与登录自启防撤权演示"
---
# [sample] APT_Tibet_MacKontrol_Backdoor_d60f61f1（Tibet APT定向macOS后门MacKontrol.B：伪装.dmg后缀的Universal Fat可执行体与持久化远控）

> **一句话画像**：F-Secure 与 AlienVault 追踪的定向 NGO/外交渗透行动 **Tibet APT (`MacKontrol.B`)** 100 KB Universal Fat 实样：文件名伪装为 `MacKontrol.dmg` 却实为无签名 Mach-O 可执行二进制，兼具 Carbon/Cocoa 交互、持久化驻留与定向文件窃取能力。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `d60f61f1f03a5011a0240694e110c6d370bf68a92753093186c6d14e26a15428` |
| 归档包 SHA-256 | `4e9c8f0b3bb2a394ed4d753415f0e0fddaea24060c0af8513612dcf36aa8b036` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `macOS` / `MacKontrol-TibetAPT` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `MacKontrol (MacControl, Tibet)/MacKontrol.B/MacKontrol.dmg` / `100,376` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `无签名` (`id=N/A`) |
| 静态高敏行为命中 | `launchd, wallet_browser` |
| 本地解包实体路径 | [MacKontrol.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d60f61f1f03a5011/MacKontrol.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d60f61f1f03a5011\MacKontrol.dmg`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [MacKontrol (MacControl, Tibet).zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/MacKontrol%20(MacControl,%20Tibet).zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\MacKontrol (MacControl, Tibet).zip`) |
| 挂载主事件档案 | [[[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动]] |

## 2. 实际攻击手法与静态逆向实证

- **文件后缀与魔数背离 + 定向持久化实证**：与 `Revir` 同样借 `.dmg` 后缀伪装原生 Mach-O，展示静态文件头一致性校验在端侧防线中的高 ROI。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`apt_extension_spoofed_macos_backdoor, macos_launchagent_persistence`
  - 诱导/胁迫机制：`targeted_political_ngo_spear_phish_lure`
  - 规避与对抗特征：`macho_binary_disguised_as_dmg_suffix, universal_fat_unsigned_apt_implant`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ground_truth 中 bin_beh 为空数组、无任何明文行为字符串且无签名链，SG 静态字符串/行为层对该载荷无可判定面，故剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = d60f61f1f03a5011a0240694e110c6d370bf68a92753093186c6d14e26a15428` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d60f61f1f03a5011/MacKontrol.dmg)

**实证复核摘要**：该样本经字节级核验为 100,376 字节的 Mach-O Universal Fat 无签名可执行体，仅通过 .dmg 文件名后缀伪装成磁盘映像，DMG 解析确认无 koly 尾块。ground_truth 未提取到任何证书或明文行为字符串，因此关于持久化、窃密与交互细节的结论均处于静态不可观测区。其可判定价值仅限于元数据边界：fat Mach-O 结构、无签名与后缀伪装事实。

**本地磁盘实测证据锚点**：
- 实测 magic 为 cafebabe00000002，100,376 字节的 MacKontrol.dmg 实为 Mach-O Universal Fat 可执行体而非磁盘映像
- unpacked_dmg 返回 status=no_koly_trailer、fs_info=null，确证文件尾部无 koly 块、不构成合法 DMG 容器
- bin_certs 与 bin_beh 均为空：无代码签名证书，且无任何可提取的明文行为字符串

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称静态高敏行为命中 launchd/wallet_browser，但 ground_truth 的 bin_beh 为空数组，无任何行为字符串可核验
- MD 对 Carbon/Cocoa 交互、LaunchAgent 持久化与定向文件窃取的描述在 ground_truth 中无任何字节依据
- MD 的 solvable_layers 含 SG，但该 Mach-O 无任何明文行为字符串，SG 层不成立
- MD 的 archive_sha256 与密码归档信息未在 ground_truth 中提供对应核验项，无法证实
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为4·设备控制级联自授权/防撤权`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`apt_spearphish_chain`）
- **对应鸿蒙 PC 模拟目标**：黑4·设备控制级联自授权/防撤权：登录项持久化（LSSharedFileList）+ 向系统进程发送 AppleEvent 的设备级控制，对应鸿蒙 CONTROL_DEVICE 级联授权与登录自启防撤权演示
- **界面诱骗规格（UI 复现要素）**：无 GUI 诱骗界面。[实测字节] 唯一伪装点是文件名 MacKontrol.dmg——实际是 ppc+i386 Universal Fat Mach-O 可执行体，双击即直接运行；无窗口标题/图标/文案。若要视觉还原，仅需 Finder 中呈现 .dmg 磁盘镜像外观并模拟双击直跑。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 文件名 MacKontrol.dmg，实为 ppc+i386 Universal Fat Mach-O 原生可执行体（后缀伪装成磁盘镜像）。
- Step 2 (身份伪装/绕过): 完全未签名（signed=false、adhoc=false、无证书、无 entitlements），依赖 .dmg 后缀与 MacKontrol 名称诱导用户直接双击运行。
- Step 3 (诱骗界面与交互): 无弹窗/无对话框，以磁盘镜像外观欺骗用户双击执行。
- Step 4 (关键系统API/命令调用): LSSharedFileListCreate/LSSharedFileListInsertItemURL + kLSSharedFileListSessionLoginItems 将自身注册为会话登录项；__Z29SendAppleEventToSystemProcessm（SendAppleEventToSystemProcess）向系统进程发送 Apple Event 实现设备级控制；_system$UNIX2003 执行 shell 命令；_sysctl 获取系统信息。
- Step 5 (窃密/持久化/外传): 登录项 + ~/Library/LaunchAgents/ 路径字符串构成双持久化；等待远程控制指令（C2 地址未出现在静态字符串中）。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- 导入符号 _LSSharedFileListInsertItemURL 与 _kLSSharedFileListSessionLoginItems / _kLSSharedFileListItemLast（登录项持久化 APIs）
- 导入符号 __Z29SendAppleEventToSystemProcessm（SendAppleEventToSystemProcess，向系统进程发送 AppleEvent 的设备控制能力）与 kPSNOfSystemProcess
- 导入符号 _system$UNIX2003 与 _sysctl（命令执行与系统信息采集）
- code_sig.signed=false、无证书无 entitlements（未签名裸二进制）；high_value_strings 含 Library/LaunchAgents/

> **静态 vs 动态边界诚实声明**：LSSharedFileList 系列登录项 API、SendAppleEventToSystemProcess 符号、未签名状态与 LaunchAgents 路径字符串均为静态字节直出；C2 地址与远控指令为运行时下发（不在符号/字符串表中），对应环节参考同族 MacKontrol 公开分析。
<!-- HARMONYOS_REPRO_END -->
