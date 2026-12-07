---
title: "macOS LoseLose（Objective-See 5.90MB 伪装街机射击游戏诱导用户亲手删毁本机文件破坏性木马实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: macOS
family: "LoseLose"
sha256: dd4e67950158511eb7c3ac1a047b551a08da73416d45c2ce3b0e507b40274840
archive_sha256: "0fa4d511f0870f596517a402d3a833ae5488f3f136c932361008a76d3cedd73d"
first_seen: "2009-09-01"
source_pool: local_objective_see
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\dd4e67950158511e\\LoseLose_LoseLose.zip"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\LoseLose.zip"
attack_surface: ["openframeworks_game_bundle", "unsigned_game_payload"]
coercion_mechanisms: ["gamified_interaction_lure"]
evasion_techniques: ["complete_playable_game_bundle", "openframeworks_runtime_bundling"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "其他社工投递"
harmony_demo_mapping: "非权限类社工：鸿蒙 PC 以 ArkUI 复刻街机射击游戏，失败/惩罚环节诱导用户通过文件选择器或应用内列表「亲手」删除测试文件，全程不申请 CUSTOM_SCREEN_RECORDING/ACCESS_USER_FULL_DISK 等权限，用于验证用户行为识别而非权限门控"
---
# macOS LoseLose（Objective-See 5.90MB 伪装街机射击游戏诱导用户亲手删毁本机文件破坏性木马实样）

> **实测定位**：Wave 39 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `dd4e67950158511eb7c3ac1a047b551a08da73416d45c2ce3b0e507b40274840` |
| **原始交付文件名 / 归档** | `LoseLose.zip` |
| **归属家族 / 赛道** | `LoseLose` / **高危权限诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2009-09-01`（来源：`local_objective_see`） |
| **实测样本大小** | `6,044,154` 字节 |
| **本地落盘路径（永久留存）** | [LoseLose_LoseLose.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/dd4e67950158511e/LoseLose_LoseLose.zip) |
| **本地归档路径** | [LoseLose.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/LoseLose.zip) |
| **父级事件档案** | [[[事件] Discord与Telegram假冒“免费游戏内测Playtest”诱导运行窃密木马案]] |

## 2. 核心发现摘要

Objective-See 收录的经典破坏性 macOS 游戏木马 **`LoseLose`**（5.90 MB，内含 45 个完整游戏目录与 `lose lose/data/` 素材资源）。该样本以完整可玩的太空射击小游戏作为交互外衣，将受害者本机用户目录下的真实文件映射为游戏中的敌机——玩家每击落一架外星敌机，程序便以当前用户权限永久删除一个真实的个人文件，属于典型的“交互游戏化伪装诱导用户授权并自毁资产”边界对照样本。

## 3. 逆向与静态结构实证

- 完整游戏包结构：45 个归档成员涵盖 `.app` 与 `lose lose/data/` 图像音效资产（5.90 MB），表面行为与常规独立小游戏毫无二致。
- 行为边界教学价值：无需提权或漏洞利用，仅凭用户主动运行未签名游戏即在用户主目录实施批量静默删档，凸显 `HSDR` 对非文件管理器进程批量删除用户文档目录的异常行为兜底价值。

## 4. 完整诱导与攻击链还原

以免费独立小游戏诱骗下载运行 -> 玩家启动游戏开始游玩 -> 每次击杀事件在后台静默删除当前用户主目录中的随机个人文件。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`macOS-Trojanized-Game-App`, `macOS-Destructive-File-Wiper`
- **诱导心理机制**：`arcade-game-play-interaction-trap`, `gamified-destructive-action`
- **对抗逃逸特征**：`45-member-complete-game-bundle`, `user-context-legitimate-file-deletion`
- **分层落地判定**：`SG` 标识已知破坏性游戏木马签名与无公证小游戏；`HSDR` 对非 Finder/清理工具进程高频连续 `unlink()` 删除用户 `Documents`/`Desktop` 文档实施行为熔断（与勒索软件批量破坏检测同构）；`3B-Agent` 实时阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 主载荷 Mach-O 的 urls/certs/beh_hits 全为空，缺乏可判定的诱骗 UI 或破坏性原语字符串，故剔除 SG 静态层。
- **落盘二进制精确校验**：`SHA-256 = dd4e67950158511eb7c3ac1a047b551a08da73416d45c2ce3b0e507b40274840` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/dd4e67950158511e/LoseLose_LoseLose.zip)

**实证复核摘要**：本地解包确证这是一个基于 openFrameworks 的 macOS 街机游戏 bundle：归档 18 个成员，主可执行 3,691,880 字节 32 位 Mach-O，无 URL、无证书、无行为字符串命中，资源均为常规音画素材。MD 的 “45 个成员” 与 “击落敌机删除真实文件” 两项关键结论均无法在 ground_truth 中复核，前者被实测数字直接否定，后者缺乏任何静态原语支撑。该样本应作为结构性对照样本重写，破坏性行为断言须待动态沙箱或反汇编确认后再行补录，当前不得以已有 MD 口径进入手法比例统计。

**本地磁盘实测证据锚点**：
- 归档 LoseLose_LoseLose.zip 实测 6,044,154 字节、magic `504b03040a000000`，SHA-256 `dd4e67950158511eb7c3ac1a047b551a08da73416d45c2ce3b0e507b40274840`，与 MD 主哈希一致。
- 解包实测 18 个成员，含 `lose lose/lose lose.app/Contents/MacOS/lose lose`（3,691,880 字节 Mach-O，magic `cefaedfe`）及 data/ 下音效、字体、贴图资源。
- 主 Mach-O 的 urls 为空、certs 为空、beh_hits 为空；另检出 openFrameworks-Info.plist（CFBundleIdentifier=com[.]yourcompany[.]openFrameworks）。

**自查纠偏记录（较旧版报告修正项）**：
- MD 多处声称 “45 个归档成员 / 45 个完整游戏目录”，ground_truth 实测 total_members 仅 18，成员数量陈述与实测严重不符。
- ground_truth 的 member_names 仅列出 15 条，少于 total_members=18，另有成员名称未提供，解包清单不完整。
- MD 核心叙事 “每击落一架敌机即永久删除一个真实个人文件” 在主 Mach-O 的 urls/certs/beh_hits 中无任何字符串或行为命中支撑，属不可复核的行为断言。
- MD 的 archive_sha256 `0fa4d511f0870f596517a402d3a833ae5488f3f136c932361008a76d3cedd73d` 无对应实测；ground_truth 实测归档 SHA-256 为 `dd4e67950158511eb7c3ac1a047b551a08da73416d45c2ce3b0e507b40274840`，与 MD 主 sha256 字段一致，两个归档哈希口径需澄清。
- MD 正文 “5.90 MB” 与实测 6,044,154 字节（约 5.76 MiB）存在换算口径差异。
- 初筛 E2-UNEXTRACTED-ZIP 已被本轮解包修正，但解包字段仍不完整。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`其他社工投递`
- **方案 A 归属赛道**：`其他用户行为诱骗`（细分类型：`other`）
- **对应鸿蒙 PC 模拟目标**：非权限类社工：鸿蒙 PC 以 ArkUI 复刻街机射击游戏，失败/惩罚环节诱导用户通过文件选择器或应用内列表「亲手」删除测试文件，全程不申请 CUSTOM_SCREEN_RECORDING/ACCESS_USER_FULL_DISK 等权限，用于验证用户行为识别而非权限门控
- **界面诱骗规格（UI 复现要素）**：窗口载体：OpenFrameworks/GLUT 全屏街机射击游戏窗口，含计分与排行榜提交 [实测字节：链接 GLUT/OpenGL/QuickTime/AudioToolbox]。无系统弹窗、无密码框、无 TCC 授权页；游戏失败/惩罚环节以游戏内文字诱导玩家自行删文件，逐字文案静态未还原，建议按「输掉游戏需删除文件作为惩罚」的同族交互复刻 [同族参考]。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 5.9MB i386 未签名 OpenFrameworks 游戏包（Objective-See 语料），无开发者证书与 Entitlements [实测字节]
- Step 2 (身份伪装/绕过): 完整可玩的街机射击游戏外衣，链接 OpenGL/GLUT/QuickTime/AudioToolbox/Carbon，运行形态即普通小游戏，无权限申请 [实测字节]
- Step 3 (诱骗界面与交互): 以游戏失败惩罚/任务机制诱导用户亲手删除本机文件；触发点与逐字文案静态未解出（high_value_strings 为空）[同族参考]
- Step 4 (关键系统API/命令调用): objc_classes/objc_methods 均为空，属 C++ OpenFrameworks 形态，删除逻辑位于 C++ 层；静态未见录屏/全盘/键盘等 TCC 相关调用 [实测字节]
- Step 5 (窃密/持久化/外传): 删除用户文件造成破坏，并将排行榜数据提交至 hxxp://www[.]stfj[.]net/loselose/highscore[.]php（URL 内嵌明文 admin_user/admin_pass）[实测字节]

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- code_sig：signed=false、adhoc=false，entitlements/certs 均为空（完全未签名游戏包）
- 链接 OpenGL、GLUT、QuickTime、AudioToolbox、Carbon 框架，objc_classes 与 objc_methods 为空（C++ 游戏形态）
- URL：hxxp://www[.]stfj[.]net/loselose/highscore[.]php?action=submit&admin_user=stfjnet_loselo2&admin_pass=AF8UQTjgAhgja9242&name=（排行榜上报且明文带账号口令）

> **静态 vs 动态边界诚实声明**：未签名、游戏框架与 highscore.php 明文凭据为静态实证；文件删除的触发方式与诱导文案静态未还原（无高价值字符串），按 Objective-See 档案同族动态行为标注；pt_dossier 的行为2/ACCESS_USER_FULL_DISK 映射属推断，静态证据未见对应权限调用，故按纯用户行为诱骗复现。
<!-- HARMONYOS_REPRO_END -->
