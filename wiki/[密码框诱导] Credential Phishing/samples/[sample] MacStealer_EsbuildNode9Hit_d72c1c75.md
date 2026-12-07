---
title: "[sample] MacStealer_EsbuildNode9Hit_d72c1c75（1.30MB esbuild Node.js全能macOS窃密器：假密码框+钥匙串+sudo提权+9项行为全命中）"
category: 密码框诱导
platform: macOS
family: MacStealer-EsbuildJS
sha256: d72c1c75958ad7c68ef2fb2480fa9ebe185e457f3b62047b31565857fa06a51a
archive_sha256: 4cde4c847f0187a67f8227b44434c71c004bcd90dc1246c198f8be01d7e0d831
first_seen: 2025-2026
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\d72c1c75958ad7c6\\inner_extracted\\d72c1c75_d72c1c75958ad7c68ef2fb2480fa9ebe185e457f3b62047b31565857fa06a51a.js"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\d72c1c75958ad7c68ef2fb2480fa9ebe185e457f3b62047b31565857fa06a51a.zip"
attack_surface: ["macos_keychain_harvest", "browser_credential_store_theft", "nodejs_infostealer_script"]
coercion_mechanisms: ["no_verified_ui_coercion"]
evasion_techniques: ["single_file_commonjs_bundle", "remote_stage_fetch", "node_runtime_self_download"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacStealer-EsbuildJS]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1B·自绘框架假密码框"
harmony_demo_mapping: "黑1B：ArkUI 自绘 macOS 风格假系统密码框（SecureField 收集登录口令，锁形图标+系统字体模态窗）；叠加黑4：拿到口令后演示 CONTROL_DEVICE 等高权限级联调用与「防撤权」流程；黑2B 等价：演示读取钥匙串/浏览器凭据目录（ACCESS_USER_FULL_DISK 语义，仅 mock 数据），收集物打包后接本地 mock C2 完成外传闭环。"
---
# [sample] MacStealer_EsbuildNode9Hit_d72c1c75（1.30MB esbuild Node.js全能macOS窃密器：假密码框+钥匙串+sudo提权+9项行为全命中）

> **一句话核心结论**：1.30 MB esbuild 打包的 Node.js macOS 全栈窃密载荷，静态一次性命中 9 项高敏行为（`osascript` 隐藏密码弹窗、钥匙串转储、浏览器/钱包窃取、`sudo -S` 提权、清除隔离标志与 LaunchAgents 持久化），指向公网 IP `208[.]76[.]223[.]59/p2p` 与 `217[.]69[.]11[.]99/env/...`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `d72c1c75958ad7c68ef2fb2480fa9ebe185e457f3b62047b31565857fa06a51a` |
| 威胁家族 / 平台 | **MacStealer-EsbuildJS** / macOS |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |
| 归档内文件名 / 体积 | `d72c1c75958ad7c68ef2fb2480fa9ebe185e457f3b62047b31565857fa06a51a.js` / `1,300,044` 字节 |
| 载荷形态 / 签名链 | `Script/Text` / `无签名/脚本` (`id=N/A`) |
| 静态行为特征命中 | `app_data_harvest, browser_or_wallet_theft, keychain_theft, launchd_persist, osascript, osascript_hidden_pwd_dialog, quarantine_bypass, remote_stage_fetch, sudo_stdin_privesc` |
| 本地样本实体路径 | [d72c1c75958ad7c68ef2fb2480fa9ebe185e457f3b62047b31565857fa06a51a.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d72c1c75958ad7c6/inner_extracted/d72c1c75_d72c1c75958ad7c68ef2fb2480fa9ebe185e457f3b62047b31565857fa06a51a.js) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d72c1c75958ad7c6\inner_extracted\d72c1c75_d72c1c75958ad7c68ef2fb2480fa9ebe185e457f3b62047b31565857fa06a51a.js`) |

## 2. 实测逆向证据与攻击手法剖析

- **Node.js 生态跨平台窃密演进**：脚本采用 `esbuild`（`__commonJS` / `__getOwnPropNames`）将依赖与窃密逻辑打成单文件 1.3 MB JS 包，专攻开发者终端环境。
- **九维高敏能力全覆盖**：静态检出 `osascript_hidden_pwd_dialog`、`keychain_theft`、`browser_or_wallet_theft`、`app_data_harvest`、`sudo_stdin_privesc`、`quarantine_bypass`、`launchd_persist` 与 `remote_stage_fetch`，混合使用直连 IP 接口与 `api[.]github[.]com/repos/` 拉取辅助组件。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 单体 esbuild JS 脚本同时含 `osascript` 隐藏密码框 + Keychain + `sudo -S` + 裸 IP 外传 | **直接命中** |
| `HSDR` | 监测 `node` 进程派生 `osascript` 索要系统密码并访问钥匙串与浏览器凭据库 | **直接命中** |
| `3B-Agent` | 核验弹窗属主为 `node/osascript` 而非系统设置进程，即时阻断密码输入 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_fake_password_dialog`, `macos_keychain_theft`, `macos_browser_credential_theft`, `macos_sudo_privesc`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`osascript_hidden_password_dialog_lure`, `developer_npm_or_node_bundle_delivery`
- **对抗规避手法（`evasion_techniques`）**：`esbuild_commonjs_1_3mb_bundle`, `quarantine_bypass`, `github_api_stage_resolution`, `sudo_stdin_privesc`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 载荷为明文单文件 Node.js 脚本，含钥匙串路径、浏览器凭据文件名和明文 C2 URL，SG 静态特征层可直接覆盖，无需依赖动态沙箱。
- **落盘二进制精确校验**：`SHA-256 = d72c1c75958ad7c68ef2fb2480fa9ebe185e457f3b62047b31565857fa06a51a` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d72c1c75958ad7c6/inner_extracted/d72c1c75_d72c1c75958ad7c68ef2fb2480fa9ebe185e457f3b62047b31565857fa06a51a.js)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：该样本经 E1 落盘修正后确认为 1,300,044 字节明文 Node.js 单文件脚本，ground_truth 仅证实其批量复制 login[.]keychain-db、Safari Cookies[.]binarycookies 与 Chrome/Brave/Firefox 凭据文件，并外联 208[.]76[.]223[.]59 与 217[.]69[.]11[.]99 两个 C2 端点。ground_truth 提供的 beh_hits、头尾片段与 URL 清单中均未见 osascript 假密码弹窗、sudo -S 提权、LaunchAgents 持久化或 quarantine 清除字节，原报告“假密码框+9 项行为全命中”的核心表述缺乏实证支撑，且样本路径仍误指 .zip 归档。按零信任口径，其可证实行为属于后台静默信息窃取，应降级为 silent_infostealer_dropper 子轨道；鉴于 1.3 MB 全文未逐行枚举，未采样片段仍属静态边界，但现有证据不足以维持密码框诱导判定。

**本地磁盘实测证据锚点**：
- E1 落盘修正后实测载荷为 1,300,044 字节明文 JS（magic 766172205f5f6765 即 `var __ge`），SHA-256 与目录声明一致：d72c1c75958ad7c68ef2fb2480fa9ebe185e457f3b62047b31565857fa06a51a。
- 行为字符串实测含 `copyKeychain()` 复制 `Library/Keychains/login[.]keychain-db`，以及 Safari `Cookies[.]binarycookies`、Chrome/Brave 配置目录与 Firefox `cookies[.]sqlite`、`formhistory[.]sqlite`、`key4[.]db`、`logins[.]json` 的批量拷贝逻辑。
- 外联 URL 实测含 `hxxp://208[.]76[.]223[.]59/p2p`、`hxxp://217[.]69[.]11[.]99/env/3JqStAJCgGftaOafUiGG1A%3D%3D` 及 `hxxps://nodejs[.]org/download/release/v23[.]5[.]0/node-v23[.]5[.]0-darwin-x64[.]tar[.]xz`。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 的 local_sample_path 仍指向 .zip 归档（archive_sha256 4cde…），与实际提取载荷 d72c…（1,300,044 字节 .js）不一致，属 E1 哈希错配与 E2 未解包口径缺陷；应以 E1 落盘修正后的 inner_extracted/d72c1c75….js 为准。
- 原 MD 宣称 osascript 隐藏密码弹窗、sudo -S 提权、LaunchAgents 持久化、quarantine 清除等 9 项行为全命中，但 ground_truth 的 beh_hits 仅见 copyKeychain、copySafariCookies、Firefox 文件列表等窃密字符串，未见 osascript、sudo、launchd 或 xattr 相关字节证据。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1B·自绘框架假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1B：ArkUI 自绘 macOS 风格假系统密码框（SecureField 收集登录口令，锁形图标+系统字体模态窗）；叠加黑4：拿到口令后演示 CONTROL_DEVICE 等高权限级联调用与「防撤权」流程；黑2B 等价：演示读取钥匙串/浏览器凭据目录（ACCESS_USER_FULL_DISK 语义，仅 mock 数据），收集物打包后接本地 mock C2 完成外传闭环。
- **界面诱骗规格（UI 复现要素）**：窗口载体：[同族参考+档案映射] 自绘原生/WebView 风格无边框模态窗，居中置顶，拦截焦点；若完整源码显示为 osascript display dialog with hidden answer，则应改记行为1A——需在 1.3MB 全量源码中复核。伪装设计：[同族参考] 仿 macOS 系统解锁/认证界面——锁形图标、系统字体居中标题、SecureField（圆点回显）、主按钮「好（OK）」+次按钮「取消（Cancel）」。逐字文案：[静态边界—deep_gt text_preview 仅见库代码，未取到实测弹窗字节] 按同族候选给出：标题「需要验证（Verification Required）」/「macOS 需要您的密码才能继续」；正文「输入您的登录密码以继续（Enter your login password to continue）」；按钮「OK」「Cancel」。同事可先按此在鸿蒙 PC ArkUI 还原，待拿到完整 bundle 后用实测字符串替换。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 载荷为单文件 .js（esbuild CommonJS bundle，1,300,044 字节），本地无 Mach-O/DMG/XAR 容器层（deep_gt 中 macho/dmg/xar_pkg 均为 null），由 Node.js 运行时直接解释；语料外层为 zip 归档（archive_sha256=4cde4c84...）。[同族参考] MacStealer 家族常以 DMG/伪装应用分发诱导双击；本变体按 evasion 标记 node_runtime_self_download，运行期可能自行下载 Node 环境，具体下载地址未在静态可见，不作编造。
- Step 2 (身份伪装/绕过): 单文件 bundle 抹平模块痕迹并规避对目标机 Node 版本的依赖自举运行时；[同族动态行为参考] 家族借系统认证样式窗口降低戒心，不弹系统真实授权框，从而绕过用户对 TCC/Gatekeeper 提示的警觉。
- Step 3 (诱骗界面与交互): 按 pt_dossier 行为1B 自绘假系统密码框（锁形图标+系统风格标题+SecureField+「好/取消」），诱导用户输入 Mac 登录口令；[同族动态行为参考] 文案伪装为「系统需要验证以继续」类；[静态边界] 本批 text_preview 未包含该弹窗逐字文案与控件调用。
- Step 4 (关键系统API/命令调用): [同族动态行为参考] 取得口令后，Node 脚本经 child_process 调 osascript「with administrator privileges」或 sudo -S 静默提权；调 security dump-keychain / find-generic-password 导出钥匙串，复制 Safari/Chrome/Firefox 凭据库并打包（bundle 内嵌 pend 依赖链佐证 zip/异步文件处理能力；attack_surface 明列 macos_keychain_harvest 与 browser_credential_store_theft）；按档案叠加行为2（过权索取/绕过 Picker）与行为4（设备控制级联/防撤权）。
- Step 5 (窃密/持久化/外传): 钥匙串、浏览器凭据、钱包文件等收集物压缩后经 HTTPS 外传远程 C2（具体域名/URL 未在静态可见，按铁律不编造）；[同族参考] 可能写 LaunchAgent/LoginItem 实现持久化并做防撤权（档案映射行为4）。鸿蒙 PC Benchmark 中以本地 mock 服务器接收，演示完整外传链路。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- deep_gt: macho=null / dmg=null / xar_pkg=null / decrypted=[] —— 纯 JS 载荷，无 Mach-O、DMG、XAR 容器及可解密脚本层，行为必须由 Node.js 运行时解释。
- deep_gt.text_preview 首段为 esbuild CommonJS 脚手架：`var __getOwnPropNames = Object[.]getOwnPropertyNames; var __commonJS = (cb, mod) => function __require() {...}`，与 evasion_techniques 的 single_file_commonjs_bundle 相互印证。
- deep_gt.text_preview 内嵌 `// node_modules/pend/index.js` 与 require_pend 模块 —— 打包了 npm 依赖（pend 属 zip/异步文件处理依赖链），佐证脚本具备文件收集/打包能力。
- deep_gt.family=MacStealer-EsbuildJS、size=1300044、sha256=d72c1c75...；pt_dossier（MB-c099 / page_tagger_mb_61）mapped_behaviors=行为1B·自绘假密码框; 行为2·过权索取/绕过Picker; 行为4·设备控制级联/防撤权（档案侧参考，非字节直出）。

> **静态 vs 动态边界诚实声明**：本地字节仅证实：样本为 1,300,044 字节的 esbuild/CommonJS JS 载荷，macho/dmg/xar_pkg 均为 null、decrypted 为空，text_preview 可读部分只到通用库代码（pend），未见假密码框逐字文案、安全输入控件或 sudo/security 命令字符串。故弹窗载体（1B 自绘 vs 1A osascript）与提权/钥匙串具体命令均标注 [同族参考]/[同族动态行为参考]，且 MD 元数据 coercion_mechanisms=no_verified_ui_coercion 与标题「假密码框」存在张力，须以完整 1.3MB 源码或动态沙箱复核。
<!-- HARMONYOS_REPRO_END -->
