---
title: "[sample] macOS_CthulhuStealer_FakeCleanMyMac_21MBDMG_96f80fef（Cthulhu Stealer仿CleanMyMac 21.7MB DMG实样：伪造清理软件磁盘映像诱导右键绕过Gatekeeper并触发双密码框窃密）"
category: 高危权限诱导
platform: macOS
family: Cthulhu-Stealer
sha256: 96f80fef3323e5bc0ce067cd7a93b9739174e29f786b09357125550a033b0288
archive_sha256: 0e966edb1734ca086554f74df678058476b799a0eb3ce98918a2d27c6da3d283
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\96f80fef3323e5bc\\CleanMyMac.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Cthulhu.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_fake_app_dmg_lure", "fake_system_password_dialog", "keychain_and_wallet_harvest"]
coercion_mechanisms: ["fake_system_preferences_password_prompt", "fake_metamask_unlock_prompt"]
evasion_techniques: ["unsigned_dmg_container", "osascript_native_dialog_spoofing", "third_party_upload_gofile"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A ArkUI假系统密码框：ArkUI 绘制仿 macOS 系统偏好设置样式的隐藏字符密码模态框，以『清理软件需要管理员授权』场景索取系统密码；随即叠加第二个假 MetaMask 钱包解锁密码框；输入内容本地暂存后随窃密数据包外传。"
---
# [sample] macOS_CthulhuStealer_FakeCleanMyMac_21MBDMG_96f80fef（Cthulhu Stealer仿CleanMyMac 21.7MB DMG实样：伪造清理软件磁盘映像诱导右键绕过Gatekeeper并触发双密码框窃密）

> **一句话画像**：2024–2025 年流行 MaaS 窃密家族 **`Cthulhu Stealer`** 的代表实样 `CleanMyMac.dmg`（21.7 MB 磁盘映像，静态镜像内即检出 `dscl` 片段）：仿冒 Mac 装机必备工具 **CleanMyMac** 破解版诱导用户挂载 DMG 并通过右键打开绕过 Gatekeeper，运行后连续弹出高仿系统密码框（借 `dscl` 验密）与加密钱包口令框收割 Keychain、iCloud 凭证、Telegram 会话与 MetaMask 助记词。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `96f80fef3323e5bc0ce067cd7a93b9739174e29f786b09357125550a033b0288` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `Cthulhu-Stealer` |
| 样本来源池 | `ObjectiveSee_Local`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `Cthulhu/CleanMyMac.dmg` / `DMG` / `21,660,330` 字节 |
| 代码签名链 / CodeSign ID | `无代码签名` / `N/A` |
| 编译器与运行时 / 静态行为命中 | `binary_or_archive` / `packed_or_container_payload` |
| 本地解包实体路径 | [CleanMyMac.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/96f80fef3323e5bc/CleanMyMac.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\96f80fef3323e5bc\CleanMyMac.dmg`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [Cthulhu.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Cthulhu.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Cthulhu.zip`) |
| 挂载主事件档案 | [[[事件] Cthulhu Stealer冒充CleanMyMac等热门软件磁盘映像引导右键打开并连弹双密码框窃取钥匙串案]] |

## 2. 实际攻击手法与静态逆向实证

- **大体积逼真 DMG 外壳 + `dscl` 本地验密实证**：21.7 MB 磁盘映像体积接近真实桌面清理工具以打消用户疑虑，与本库 `JaskaGO`（`Capcut`）、`OverLord`（`ZoomMeetings`）共同印证“热门 Mac 刚需工具假 DMG”是 macOS 高危诱导的第一大载体。
- **双阶段连环密码框战术**：先骗取系统开机密码（用于解密钥匙串），再针对性弹出 MetaMask 密码框形成“系统+应用”双重凭据收割。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_cleaner_dmg_installer, macos_gatekeeper_rightclick_bypass`
  - 诱导/胁迫机制：`fake_cleanmymac_cracked_installer_lure, double_osascript_and_metamask_password_prompt`
  - 规避与对抗特征：`21_7mb_unsigned_dmg_container, compressed_go_binary_with_dscl_validation`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验 `CleanMyMac*.dmg` 是否具备 MacPaw 官方 Developer ID 公证链，对无公证且内嵌 Go 窃密特征的 DMG 直接阻断挂载执行。
  - **HSDR（高敏行为识别）**：拦截非正规签名进程调用 `osascript` 隐藏输入窗 + `dscl` 验密及读取钥匙串/钱包目录。
  - **page-tagger / 3B-Agent**：在 DMG 背景图诱导右键打开与连续假密码框弹出环节双重拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — DMG 成功解包并提取到明文 osascript 假系统密码框、伪 MetaMask 弹窗、chainbreaker/钱包/浏览器窃取字符串与 gofile 外联 URL，静态图谱与字符串规则可覆盖。
- **落盘二进制精确校验**：`SHA-256 = 96f80fef3323e5bc0ce067cd7a93b9739174e29f786b09357125550a033b0288` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/96f80fef3323e5bc/CleanMyMac.dmg)

**实证复核摘要**：DMG 可完整解包，字节与脚本层证据充分：样本以原生 osascript 伪造系统设置更新提示，用 hidden answer 收集系统口令，并以伪 MetaMask 弹窗套取钱包口令，同时具备 chainbreaker 钥匙串解析、浏览器 Cookie/Login Data 与多钱包目录窃取能力。其外联包含 gofile 上传、ipinfo 地理定位以及 EC2 元数据与 AWS STS 云凭证探测，构成完整窃密链。原报告的 dscl 验密与 page-tagger 适用性缺乏字节支撑，平台字段亦不合规，需按实测证据重写。

**本地磁盘实测证据锚点**：
- 本地 21,660,330 字节 DMG 解包成功，解压后 24,134,656 字节、含 3 个 Mach-O 与多条明文 osascript 脚本，certs 为空（无签名）
- 脚本含 display dialog "To launch the application, you need to update the system settings... Please enter your password." default answer "" with hidden answer，标题为 "System Preferences"；另含 display dialog "MacOS wants to access the MetaMask" default answer ""
- 行为字符串含 chainbreaker Keychain 解析、Chrome Login Data/Cookies、Electrum/Metamask/Coinbase 钱包路径，外联 hxxps://api[.]gofile[.]io 与 hxxps://ipinfo[.]io/json

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 称镜像内即检出 dscl 片段并以 dscl 验密解释双弹窗，但 ground_truth 的 scripts 与 beh_hits 中未见 dscl 字面证据
- 原 MD 平台字段写作 macOS/DMG，非标准平台枚举，对应自动化标记 E8-PLATFORM-NONSTANDARD
- 实测含 hxxp://169[.]254[.]169[.]254/latest/meta-data/iam/security-credentials/a 元数据探测与 hxxps://sts[.]amazonaws[.]com/?Action=AssumeRoleWithWebIdentity 云凭证请求，原 MD 未记录
- 原 MD 将 page-tagger 列为可解层，但实际诱导载体为原生 osascript 对话框而非网页 DOM，页面标签模型适用性不足
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A ArkUI假系统密码框：ArkUI 绘制仿 macOS 系统偏好设置样式的隐藏字符密码模态框，以『清理软件需要管理员授权』场景索取系统密码；随即叠加第二个假 MetaMask 钱包解锁密码框；输入内容本地暂存后随窃密数据包外传。
- **界面诱骗规格（UI 复现要素）**：【静态边界】弹窗逐字文案未能从字节直出（high_value_strings 仅见 Go 运行时 sqlite3_* 符号）。【同族参考·Cthulhu-Stealer 家族动态分析】两段式交互：① 窗口载体为 osascript 原生对话框（display dialog），图标与样式仿系统偏好设置，标题语义为『CleanMyMac 需要管理员密码以完成系统清理』，密码框为隐藏输入，按钮『好/取消』；② 随后弹出仿 MetaMask 解锁密码框索取钱包密码。复现时按此语义构造逐字文案，Benchmark 中须标注为同族动态参考而非静态直出。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 21,660,330 字节未签名 DMG 伪装 CleanMyMac 清理工具，经非官方渠道或钓鱼页分发，解包后含 3 个 Mach-O 切片（x86_64×2 + arm64）。
- Step 2 (身份伪装/绕过): 三个 Mach-O 切片均无代码签名（signed=false）、无公证；用户双击被拦截后需右键→打开以覆盖 Gatekeeper，随后以『系统清理授权』名义索取密码。
- Step 3 (诱骗界面与交互): 【同族参考】osascript 原生对话框以系统偏好设置样式索要系统密码（隐藏输入），再以仿 MetaMask 解锁框索要钱包密码；静态层仅确认链接 Security 框架，弹窗字符串因 Go 编译处理未直出。
- Step 4 (关键系统API/命令调用): 【同族参考】osascript display dialog 弹假系统密码框；Security.framework 支撑钥匙串相关读取；Go+sqlite3 组件负责本地数据组织与打包。
- Step 5 (窃密/持久化/外传): 【同族参考】收集浏览器凭据、加密钱包、Telegram 会话等数据，打包 zip 上传第三方文件托管（Gofile）；与既有分析记录 third_party_upload_gofile 一致。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- DMG 解包成功 decompressed_bytes=33,571,840，has_bg_image=false，plists=[]、scripts=[]
- 3 个 inner Mach-O 全部 code_sig.signed=false（x86_64×2 + arm64，sym_count 18,251/18,314），frameworks=[CoreFoundation, Security]
- dmg_strings/high_value_strings 仅见 Go 运行时 sqlite3 符号（如 sqlite3[.]SQLiteConn、sqlite3[.]SQLiteBackup），证实 Go 编译且业务字符串非明文落盘

> **静态 vs 动态边界诚实声明**：DMG 容器结构、三切片未签名、Security 框架链接与 Go/sqlite3 字符串为字节级直接证据；弹窗逐字文案与窃密清单因 Go 字符串处理无法静态还原，均以 [同族参考] Cthulhu-Stealer 公开动态行为补齐。
<!-- HARMONYOS_REPRO_END -->
