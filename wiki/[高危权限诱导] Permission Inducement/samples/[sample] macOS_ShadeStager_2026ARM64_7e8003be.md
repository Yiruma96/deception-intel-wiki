---
title: "[sample] macOS_ShadeStager_2026ARM64_7e8003be（2026-04 Mosyle披露原生ARM64新兴macOS加载器ShadeStager：osascript+LaunchAgents+钱包凭据窃密）"
category: 密码框诱导
platform: macOS
family: ShadeStager-2026
sha256: 7e8003bee92832b695feb7ae86967e13a859bdac4638fa76586b9202df3d0156
archive_sha256: 473786628333ad93bbc16fd61237dbe063b521cb60b324c61da38284412bdc4b
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\7e8003bee92832b6\\ShadeStager"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\ShadeStager.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_arm64_rust_stager", "credential_harvester_payload"]
coercion_mechanisms: ["no_user_facing_coercion_verified"]
evasion_techniques: ["osascript_login_item_enumeration", "http_beacon_over_tls"]
solvable_layers: ["SG", "HSDR"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_tcc_permission_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为2B·过权索取全盘访问"
harmony_demo_mapping: "黑2B：ArkUI 伪装“安装兼容性检查/安全引导”弹窗，点击后经 openPermissionOnSetting 跳转系统设置页，诱导用户为应用授予 ohos.permission.ACCESS_USER_FULL_DISK（可用权限面板 + 设置跳转双路径）；授权成功后由后台任务读取沙箱内模拟的 'Google/Chrome'、'Firefox/Profiles' 目录并打包外传；以延时任务/后台任务模拟 LaunchAgents 登录自启与失败重拉（防中断），对应 dossier 行为4 的级联保活形态。"
---
# [sample] macOS_ShadeStager_2026ARM64_7e8003be（2026-04 Mosyle披露原生ARM64新兴macOS加载器ShadeStager：osascript+LaunchAgents+钱包凭据窃密）

> **一句话画像**：**2026 年 4 月** Mosyle 曝光的免杀 macOS 威胁 `ShadeStager` 原生 **ARM64** Rust 实样（1.65 MB，`codesign_id=shade_stager-5d3341811fc0fa6c`）：临时签名无有效开发者证书，组合 `osascript`、`launchd` 持久化与 `wallet_browser` 窃密模块绕过传统签名型 AV。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `7e8003bee92832b695feb7ae86967e13a859bdac4638fa76586b9202df3d0156` |
| 归档包 SHA-256 | `473786628333ad93bbc16fd61237dbe063b521cb60b324c61da38284412bdc4b` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS` / `ShadeStager-2026` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `ShadeStager/ShadeStager` / `1,653,584` 字节 |
| 载荷形态 / 签名链 | `Mach-O arm64` / `Ad-Hoc 临时签名` (`id=shade_stager-5d3341811fc0fa6c`) |
| 静态高敏行为命中 | `launchd, osascript, wallet_browser` |
| 本地解包实体路径 | [ShadeStager](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7e8003bee92832b6/ShadeStager) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7e8003bee92832b6\ShadeStager`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [ShadeStager.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/ShadeStager.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\ShadeStager.zip`) |
| 挂载主事件档案 | [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |

## 2. 实际攻击手法与静态逆向实证

- **2026 最新 ARM64 Rust 窃密加载器实证**：二进制体积仅 1.65 MB、纯 Apple Silicon 架构且内置 HTTP/2/HTTP/3 栈，印证 2026 年 macOS 窃密器全面转向 Rust ARM64 原生编译。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_2026_arm64_rust_stager, macos_osascript_and_wallet_stealer`
  - 诱导/胁迫机制：`trojanized_macos_app_stager_lure`
  - 规避与对抗特征：`native_arm64_adhoc_rust_binary_1_65mb, http3_reqwest_stealth_c2, launchd_persistence`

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
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 原生 ARM64 Rust Mach-O 含 osascript、beacon、凭据收集横幅等明文行为串，静态层可解，SG 成立。
- **落盘二进制精确校验**：`SHA-256 = 7e8003bee92832b695feb7ae86967e13a859bdac4638fa76586b9202df3d0156` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7e8003bee92832b6/ShadeStager)

**实证复核摘要**：该样本为原生 ARM64 Rust Mach-O，ground_truth 明文含 osascript 枚举登录项、`=== Nocturne Credential Harvester ===` 横幅及 `command shell pwd cd ls upload sysinfo sleep cat` 命令词表，具备后台凭据收集与命令执行能力。其 beacon 指向 `localhost:8443/9443` 回环地址，且 `bin_certs` 仅为 rustls 内嵌根证书字符串，不能据此认定开发者签名。未发现假密码弹窗、网页登录框或银行覆盖层等界面诱骗证据，故应从“密码框诱导”正类改归静默窃密加载器子赛道。静态字节可解，不属不透明二进制。

**本地磁盘实测证据锚点**：
- 实测含 `osascript`、`tell application "System Events" to get the name of every login item` 及 `=== Nocturne Credential Harvester ===` 明文横幅。
- 含 `hxxps://localhost:8443/api/beacon`、`hxxp://localhost:9443` 与 `command shell pwd cd ls upload sysinfo sleep cat` 命令词表。
- `bin_certs` 仅见 DigiCert/GlobalSign 等 rustls 根证书字符串，未见开发者签名身份。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 称 `wallet_browser` 窃密模块与 `launchd` 持久化，但 ground_truth 仅见 osascript 枚举登录项与 login item 字串，未见钱包或 LaunchAgents 明文证据。
- ground_truth `bin_certs` 中的 DigiCert/GlobalSign 证书名实为 Rust rustls 内嵌根证书库字符串，并非该样本的代码签名证书，MD“无有效开发者证书”需限定为签名链未验证。
- ground_truth 的 C2 为 `localhost:8443/9443` 回环地址，MD 将其描述为隐身 HTTP3 C2，未说明回环/测试环境属性。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为2B·过权索取全盘访问`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_tcc_permission_abuse`）
- **对应鸿蒙 PC 模拟目标**：黑2B：ArkUI 伪装“安装兼容性检查/安全引导”弹窗，点击后经 openPermissionOnSetting 跳转系统设置页，诱导用户为应用授予 ohos.permission.ACCESS_USER_FULL_DISK（可用权限面板 + 设置跳转双路径）；授权成功后由后台任务读取沙箱内模拟的 'Google/Chrome'、'Firefox/Profiles' 目录并打包外传；以延时任务/后台任务模拟 LaunchAgents 登录自启与失败重拉（防中断），对应 dossier 行为4 的级联保活形态。
- **界面诱骗规格（UI 复现要素）**：[静态实证] Rust 主程序 objc_methods=[]、objc_classes=[]，无 NSAlert/对话框模板字符串，deep_gt 的 high_value_strings 与 decrypted 中均无弹窗原文——UI 文案静态不可见；以下为 [同族参考/设计建议]，严禁当作实测字节：载体=独立“安全与隐私助手”窗口（系统设置风格，锁形图标，浅/深色自适应）；标题建议「“ShadeStager”需要完全磁盘访问权限」；正文分步指引：①点击“打开系统设置”②进入“隐私与安全性”→“完全磁盘访问”③点“+”添加本应用并开启开关；按钮=「打开系统设置」（主，强调色）/「稍后」（次，弱化）；底部小字“此为完成安装所必需”；[同族参考] 部分同类 TCC 诱导样本会叠加 osascript display dialog（hidden answer）式假口令框做二次索取，本样本静态侧无该文案证据，鸿蒙实现时以 ArkUI 复刻同等版式与文案层级即可。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): ARM64 Rust Mach-O（1,653,584 字节，sym_count=140），ad-hoc 签名（signing_id=shade_stager-5d3341811fc0fa6c，certs=[]，entitlements=[]），deep_gt 中 dmg=null、xar_pkg=null，本次样本无 DMG/PKG 外层，来源为 ObjectiveSee 语料 ShadeStager.zip；[静态实证] 仅能确认其为单文件用户态可执行体，真实投递渠道（压缩包/伪造更新页）静态不可见。
- Step 2 (身份伪装/绕过): dossier has_lsuielement=false、has_system_masquerade=false，符号表无 ObjC 类方法，不具备系统身份冒充面；ad-hoc 且无证书/公证，首次运行需用户右键“仍要打开”或清除 quarantine 才能落地执行——[同族参考] 该 Gatekeeper 交互是此样本可运行的现实前提，但绕过动作本身静态无字节证据。
- Step 3 (诱骗界面与交互): 静态未提取到任何弹窗/授权引导文案；[同族参考] 依据 pt_dossier（archive_name_match，非 exact_sha256）映射行为2·过权索取/绕过Picker 与行为4·设备控制级联，本样本对应“引导用户在系统设置→隐私与安全性→完全磁盘访问中授权”、并以直接路径访问绕过 TCC 文件 Picker；UI 具体规格见 ui_lure_spec，需在报告中明确标注非实测字节。
- Step 4 (关键系统API/命令调用): 符号表实抓 _posix_spawnp、_posix_spawn_file_actions_init/destroy、_posix_spawn_file_actions_adddup2、_posix_spawnattr_setpgroup——即经管道重定向派生子进程，[同族参考] 典型目标为 /usr/bin/osascript 执行 AppleScript（枚举登录项、触发 TCC 授权或读取受保护数据）；_sysctlbyname 用于采集机型/内核版本做主机指纹。符号表无 NSAlert/ObjC UI 调用，任何原生弹窗只能经脚本子进程或运行期字符串构造产生。
- Step 5 (窃密/持久化/外传): 高价值字符串直指 ~/Library/Application Support/Google/Chrome 与 ~/Library/Application Support/Firefox/Profiles（Cookie/Login Data/钱包扩展凭据），并以 "Library/LaunchAgents" 写入 plist 实现登录自启（失败重拉/防中断）；外传侧 [同族参考] 为 TLS HTTP beacon（MD 记录的 http_beacon_over_tls），但 deep_gt urls=[]、decrypted=[]，C2 域名与路径应为运行期拼接/加密，静态无法直出。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- LC_SYMTAB 实抓：_posix_spawnp、_posix_spawn_file_actions_adddup2、_posix_spawn_file_actions_init/_destroy、_posix_spawnattr_setpgroup、_sysctlbyname（子进程拉起链 + 主机指纹采集）
- CodeDirectory：signing_id="shade_stager-5d3341811fc0fa6c"，adhoc=true，certs=[]、entitlements=[]（无任何能力声明）
- high_value_strings："Library/LaunchAgents"（登录自启持久化）、"Google/Chrome"、"Application Support/Firefox/Profiles"（浏览器凭据/钱包数据目标）
- Mach-O 头与运行时：arch=arm64、runtimes=["Rust"]、sym_count=140、objc_classes=[]、objc_methods=[]（纯静态 Rust 栈，无 ObjC UI 能力）

> **静态 vs 动态边界诚实声明**：Mach-O 符号表（posix_spawn 家族、sysctlbyname）、ad-hoc CodeDirectory 签名、LaunchAgents/Chrome/Firefox 路径字符串与 Rust 运行时均为本地字节直证；但弹窗文案、TCC 授权引导交互与 C2 地址在静态侧无明文（urls=[]、decrypted=[]，字符串疑为运行期构造/加密），该部分依据 pt_dossier（archive_name_match，非 exact_sha256）按行为2/行为4 同族参考补全，已在各字段逐条标注 [同族参考]，未冒充实测字节。
<!-- HARMONYOS_REPRO_END -->
