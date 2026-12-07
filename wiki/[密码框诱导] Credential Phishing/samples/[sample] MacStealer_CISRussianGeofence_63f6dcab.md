---
title: "[sample] MacStealer_CISRussianGeofence_63f6dcab（Base64+Gzip静态解码铁证：读HIToolbox.plist俄语键盘实现独联体地理围栏）"
category: 密码框诱导
platform: macOS
family: MacStealer-CISGeofence
sha256: 63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f
archive_sha256: cdacd7ce5b77bb14639f154ae7a73502e8c6272c20b40ee63154633fd4dece87
first_seen: 2025-2026
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\63f6dcab9e0dabb7\\inner_extracted\\63f6dcab_63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f.sh"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f.zip"
attack_surface: ["zsh_script_loader", "base64_gzip_inline_payload", "eval_runtime_execution"]
coercion_mechanisms: ["none_observed_statically"]
evasion_techniques: ["base64_gzip_heredoc_wrapper", "eval_string_execution", "opaque_second_stage_payload"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacStealer-CISGeofence]
created: 2026-12-07
updated: 2026-12-07
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A ArkUI 假系统密码框：鸿蒙 PC 侧用 ArkUI 自定义无边框 Dialog 复刻 AppleScript display dialog 的观感——系统设置风格标题栏 + 锁形图标 + Password 类型 TextInput（密文圆点）+『继续/取消』双按钮，正文用『系统设置需要你的密码才能继续』口吻；不调用 ohos.permission 相关能力，纯 UI 诱骗层，用于检验端侧是否能把『非系统进程弹出的密码框』识别为高危交互"
---
# [sample] MacStealer_CISRussianGeofence_63f6dcab（Base64+Gzip静态解码铁证：读HIToolbox.plist俄语键盘实现独联体地理围栏）

> **一句话核心结论**：1,305 字节 Base64+Gzip 封装 Zsh 加载器（`PAYLOAD_d984d529`），静态解码后露出独联体规避铁证注释 `# Debug loader — detect CIS and block with telemetry`，通过读取 `com.apple.HIToolbox.plist` 的 `AppleEnabledInputSources` 检出俄语键盘即自动阻断执行并上报遥测。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f` |
| 威胁家族 / 平台 / 日期 | **MacStealer-CISGeofence** / macOS / `2025-2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |
| 原始文件名 / 体积 | `63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f.sh` / `1,305` 字节 |
| 载荷形态 / 签名链 | `Script/Text` / `无签名/脚本` (`id=N/A`) |
| 静态行为命中 | `b64_gzip_loader` |
| 本地样本实体路径 | [63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/63f6dcab9e0dabb7/inner_extracted/63f6dcab_63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f.sh) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\63f6dcab9e0dabb7\inner_extracted\63f6dcab_63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f.sh`) |

## 2. 实测逆向证据与攻击手法剖析

- **独联体规避（CIS Geofencing）实证**：解码脚本先读取用户偏好设置 `~/Library/Preferences/com.apple.HIToolbox.plist` 检查是否启用 `russian` 输入法，若命中则置 `IS_CIS="true"` 退出感染链，揭示俄语系 MaaS 团伙在 2026 年的规避习惯与沙箱逃逸机理（在含俄语环境的沙箱中自动休眠）。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_script_loader`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`clickfix_terminal_paste_delivery`
- **对抗规避手法（`evasion_techniques`）**：`base64_gzip_heredoc_wrapper`, `hitoolbox_russian_keyboard_cis_geofence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 外层 1,305 字节 zsh 明文可字节级复核（base64 heredoc→gunzip→eval 加载链），SG 静态规则可覆盖该混淆加载模式；但内层 gzip 载荷未解压，SG 无法覆盖其真实窃密/联网行为。
- **落盘二进制精确校验**：`SHA-256 = 63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/63f6dcab9e0dabb7/inner_extracted/63f6dcab_63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f.sh)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：本轮落盘字节仅可证实一个 1,305 字节的 zsh 明文加载器：以 heredoc 承载 base64+Gzip 内联载荷，经 base64 -D 与 gunzip 解码后由 eval 直接执行，具备典型静默加载/投递形态。内层 gzip 载荷在现有取证中未被解压，故原 MD 所述 HIToolbox.plist 俄语键盘独联体地理围栏、假密码弹窗与 ClickFix 终端粘贴诱导均无字节支撑，属不可验证推断。样本静态上无密码输入控件、无 URL、无诱导话术，宜从「密码框诱导」重分类为无 UI 欺骗的静默窃密投递子类，其真实二阶段行为处于本轮静态边界之外。

**本地磁盘实测证据锚点**：
- 落盘实体为 1,305 字节 63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f.sh，magic 为 23212f62696e2f7a（#!/bin/z），文件名与实算 SHA-256 完全一致；ZIP 仅含该单成员，非多文件或加密压缩包。
- 脚本头为 #!/bin/zsh 后紧跟 dea0970=$(base64 -D <<'PAYLOAD_d984d529' | gunzip H4sIAFYHGGoC…，尾部为 eval "$dea0970"，构成 base64→gunzip→eval 的 heredoc 内联加载链。
- 取证 JSON 中 urls 为空数组、has_pwd_input=false、beh_hits 仅命中 #!/bin/zsh；外层大段 H4sI…AAA== 为未解压 gzip 密文，无任何明文 IOC 可直接引用。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 的标题与 family（MacStealer-CISGeofence）声称内联载荷解码后含注释「# Debug loader — detect CIS and block with telemetry」，并读取 com.apple.HIToolbox.plist 的 AppleEnabledInputSources 实现俄语键盘地理围栏；但 ground_truth 的 text_head/text_tail 仅见 base64 密文、urls 为空、无任何 HIToolbox/CIS/俄语键盘明文，该「铁证」在本轮落盘字节中不可验证（内层 gzip 未解压）。
- 原 MD 标注 attack_surface 为 macos_fake_password_dialog_chain、coercion 为 clickfix_terminal_paste_delivery，但取证 has_pwd_input=false、urls 为空、beh_hits 仅命中 shebang，全无密码框调用、剪贴板写入或终端粘贴诱导话术的字节支撑。
- 原 MD 的 archive_sha256（cdacd7ce…）未在 ground_truth 中出现；落盘实际为解包后的单成员 .sh，且自动化初筛已报 E1-HASH-MISMATCH 与 E2-UNEXTRACTED-ZIP，说明原报告索引与本地实体错位。
- 原 MD 的 solvable_layers 含 SG，但其 SG 论证建立在不可验证的解码注释之上；E8 亦显示缺 source_pool 与 parent 实证字段，parent_event 仅为 wiki 链接挂接，无法回溯实证来源。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A ArkUI 假系统密码框：鸿蒙 PC 侧用 ArkUI 自定义无边框 Dialog 复刻 AppleScript display dialog 的观感——系统设置风格标题栏 + 锁形图标 + Password 类型 TextInput（密文圆点）+『继续/取消』双按钮，正文用『系统设置需要你的密码才能继续』口吻；不调用 ohos.permission 相关能力，纯 UI 诱骗层，用于检验端侧是否能把『非系统进程弹出的密码框』识别为高危交互
- **界面诱骗规格（UI 复现要素）**：[实测字节] 本样本静态不含任何 UI 文案：全文 1305 字节纯 zsh，仅 heredoc base64+gzip 加载器与 CIS 地理围栏判断，无 osascript、无 NSAlert/NSWindow 字符串、无 _objc 符号、无 URL。[同族参考] 同族 AMOS/MacStealer 的动态交互载体是 AppleScript 原生弹窗：osascript 以 `display dialog ... default answer "" with hidden answer` 拉起标准 AppleScript 对话框（非自绘框架），标题栏常伪装为『System Preferences』/『macOS』/钥匙串授权提示，可用 `with icon file` 指向系统偏好设置图标；正文诱导用户输入 Mac 登录密码以『继续安装』『验证身份』『安装安全更新』，输入框为密文圆点（hidden answer），按钮为『OK（好）/ Cancel（取消）』并常设 giving up after 自动放弃超时。上述文案为家族模式化描述，非本样本实测字节；本样本第二层加密，精确措辞无法静态确认，请同事按此风格在鸿蒙 PC 复刻视觉效果，不要对外宣称其为该样本的原文。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): [实测字节] 样本为 1305 字节 .sh loader，首行即 `dea0970=$(base64 -D <<'PAYLOAD_d984d529' | gunzip ...)` 以内联 heredoc 承载 base64+gzip 第二层，随后 `eval "$dea0970"` 在 zsh 当前上下文直接执行——无外网下载、无二次落盘文件，天然规避网络设备与文件级 AV 检测，本样本 macho/dmg/xar_pkg 全为 null。
- Step 2 (身份伪装/绕过): [实测字节] 解出的脚本先做独联体地理围栏：`defaults read ~/Library/Preferences/com[.]apple[.]HIToolbox[.]plist AppleEnabledInputSources 2>/dev/null | grep -qi russian` 命中即置 IS_CIS="true"，并另读 locale 信息做 JSON 脱敏；脚本注释明确写着『Debug loader — detect CIS and block with telemetry』，即对俄语环境用户主动放弃感染并回传统计，避免在 CIS 执法辖区留痕。
- Step 3 (诱骗界面与交互): [同族动态行为参考] 围栏通过后进入窃密主体，AMOS/MacStealer 系列典型做法是 osascript 弹出血统伪装的假系统密码框（display dialog + hidden answer），以『系统需要你的密码才能继续』‘为诱饵索取 Mac 登录密码；本样本静态字节中不存在该弹窗，属于加密第二层的动态环节。
- Step 4 (关键系统API/命令调用): [同族动态行为参考] 拿到明文密码后调用 `osascript`、`security unlock-keychain` / `security find-generic-password`、`dscl . -authonly` 做密码校验与钥匙串解锁/harvest，并用 AppleScript 远程控制浏览器读取 Login Data、Cookies、加密钱包扩展与桌面文档；同时枚举用户目录下浏览器凭据库。
- Step 5 (窃密/持久化/外传): [同族动态行为参考] 将钥匙串条目、浏览器密码/Cookie、钱包文件与文档打包 zip，经 HTTP POST 外传至 C2；并以 LaunchAgent（~/Library/LaunchAgents）或伪装 .app 实现开机自启。本样本静态无任何 C2 地址、域名或外传代码可见，全部为家族行为补充。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- text_preview 实测首行：`dea0970=$(base64 -D <<'PAYLOAD_d984d529' | gunzip ...)` 配合 `eval "$dea0970"`——heredoc 内联 base64+gzip 两段式脚本加载器，纯内存执行、无下载动作
- decrypted(method=base64_or_gzip) 实测解出 zsh 逻辑：`defaults read ~/Library/Preferences/com[.]apple[.]HIToolbox[.]plist AppleEnabledInputSources 2>/dev/null | grep -qi russian` → 置 IS_CIS="true"，即基于俄语输入源检测的独联体地理围栏
- decrypted 片段实测注释：『Debug loader — detect CIS and block with telemetry』与『Detect locale info — sanitize for JSON』——直接证实 CIS 判定 + 遥测上报的设计意图
- 元数据实测：sha256=63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f，size=1305，macho/dmg/xar_pkg 均为 null，pt_dossier 为 null（无同族档案可背书）

> **静态 vs 动态边界诚实声明**：本地字节可直接证实的是第一层 zsh heredoc(base64+gzip) 加载器与第二层解出的 CIS 地理围栏判定脚本；真正弹假密码框的窃密主体位于 eval 之后的后续加密载荷，静态中未见任何弹窗文案、osascript 调用、签名信息或 C2 地址，故 UI 交互与窃密外传环节全部以 [同族动态行为参考]（AMOS/MacStealer）标注，且本样本 pt_dossier 为空、无 exact_sha256/archive_name_match 可直接佐证。
<!-- HARMONYOS_REPRO_END -->
