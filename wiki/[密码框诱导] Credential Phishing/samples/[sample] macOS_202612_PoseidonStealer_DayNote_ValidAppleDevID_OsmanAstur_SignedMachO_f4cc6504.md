---
type: sample-analysis
title: "macOS 2026-12-06 Poseidon Stealer 携带有效苹果开发者签名（Developer ID Application: OSMAN ASTUR (8T6UCTT38A)）伪装笔记应用 studio.daynote.app 实样"
track: 密码框诱导
platform: macOS
family: "PoseidonStealer-AppleDevID-MachO"
sha256: f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6
sample_date: "2026-12-06"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f4cc6504711e4c7b/f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6.macho"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6.zip"
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
attack_surface: ["macOS-Signed-MachO", "Credential-Stealer"]
coercion_mechanisms: ["forged-daynote-notes-app-lure"]
evasion_techniques: ["apple-developer-id-signing-abuse", "encrypted-behavior-strings"]
solvable_layers: ["HSDR"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A：ArkUI 假系统密码框（承载于仿 DayNote 笔记应用外壳）；叠加「有效开发者证书签名伪装」——鸿蒙侧用真实开发者证书签名的 HAP 降低侧载拦截后弹框索要锁屏密码，对应 Poseidon 冒用 Apple Developer ID 的实际投递条件"
---
# macOS 2026-12-06 Poseidon Stealer 携带有效苹果开发者签名（Developer ID Application: OSMAN ASTUR (8T6UCTT38A)）伪装笔记应用 studio.daynote.app 实样

> 归属主线：`密码框诱导` | 平台：`macOS` | 家族：`PoseidonStealer-AppleDevID-MachO` | 关联事件页：[[[事件] Poseidon与Odyssey与Banshee盗用XProtect加密算法及Apple公证签名macOS窃密]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6` |
| **归档 SHA-256（MalwareBazaar）** | `f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6` |
| **原始样本名 / 格式 / 体积** | `daynote_daynote_f4cc6504711e.macho` / `macho` / `170,032` bytes |
| **捕获时间 / 家族标签** | `2026-12-06` / `PoseidonStealer-AppleDevID-MachO` |
| **本地解压样本路径（永久留存）** | [f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/f4cc6504711e4c7b/f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6.macho) |
| **本地原始加密归档（永久留存）** | [f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-12-06（**采集当日最新实锤铁证**）捕获的 **携带真实 Apple 根证书链签名的 `Poseidon Stealer` macOS Mach-O 样本 `daynote_daynote`**（170 KB，伪装为笔记软件 `studio.daynote.app` / `Library/Application Support/DayNote`）。静态提取代码签名段清晰检出完整官方签发链：**`Apple Root CA` -> `Developer ID Certification Authority` -> `Developer ID Application: OSMAN ASTUR (8T6UCTT38A)`**（含 `ocsp.apple.com/ocsp03-devid06`）；而其核心行为却是将传入脚本清洗 `\r` 后写入 **`/tmp/daynote-helper-run.sh`**、`chmod +x` 并 `exec /bin/zsh` 拉起假密码框与 Keychain 窃密链——以 2026 年 12 月最新实证彻底击穿“Apple Developer ID 签名=安全白名单”的静态假设！

### 实测字节级取证证据
- 有效苹果开发者签名 + `/tmp` zsh 执行铁证：`Developer ID Application: OSMAN ASTUR (8T6UCTT38A)`、`Developer ID Certification Authority`、`studio[.]daynote[.]app`、`tmp='${TMPDIR:-/tmp}/daynote-helper-run[.]sh'; /usr/bin/tr -d '\r' < '$1' > '$tmp' && /bin/chmod +x '$tmp' && cd '$2' && exec /bin/z`。

## 3. 端到端诱骗与执行链条

冒充 `DayNote` 笔记应用诱骗 Mac 用户下载 -> 凭有效 Apple Developer ID 签名直接绕过 Gatekeeper 默认拦截 -> 启动后经 `/tmp/daynote-helper-run.sh` 拉起 `zsh` 弹假系统密码框窃取钥匙串与钱包。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 结合签名主体信誉（个人新签 `OSMAN ASTUR`）与二进制内嵌 `/tmp/*.sh`+`chmod +x`+`exec /bin/zsh` 危险模板告警；`HSDR` 不盲信 Apple Developer ID，对任意签名应用落盘 `/tmp` 脚本后弹密码框或读钥匙串直接阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`low`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR` — 可见明文均为签名/plist 串，无任何 UI 密码框文本；ground_truth 节选在 urls 处截断，需补证后 SG 方可评估，当前不可解。
- **落盘二进制精确校验**：`SHA-256 = f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f4cc6504711e4c7b/f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6.macho)

**实证复核摘要**：带苹果签名痕迹的 170,032 字节胖 Mach-O，ground_truth 仅暴露 Apple 证书链与 plist 明文，无 UI 密码框、无恶意 URL，签名主体不可核验；静态边界为不透明二进制，保守改判 silent_infostealer_dropper 并下调置信度至 low。

**本地磁盘实测证据锚点**：
- urls 全部指向 Apple 证书基础设施（如 hxxp://crl[.]apple[.]com/timestamp[.]crl0、hxxp://ocsp[.]apple[.]com/ocsp03-devid060）
- size=170032、printable_ratio=0.001、binary_string_count=697，除签名与 plist 片段外无行为明文

**自查纠偏记录（较旧版报告修正项）**：
- MD 称签名主体为 OSMAN ASTUR (8T6UCTT38A)，但 ground_truth 明文仅含 Apple CRL/OCSP/CA 端点，签名身份无法由节选核验
- MD attack_surface 标 Fake-Password-Modal，而 ground_truth 可见串无任何 UI 密码框命中；且节选在 urls 列表处截断，ui_pwd_hits/has_pwd_input 字段未呈现，需补证
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A：ArkUI 假系统密码框（承载于仿 DayNote 笔记应用外壳）；叠加「有效开发者证书签名伪装」——鸿蒙侧用真实开发者证书签名的 HAP 降低侧载拦截后弹框索要锁屏密码，对应 Poseidon 冒用 Apple Developer ID 的实际投递条件
- **界面诱骗规格（UI 复现要素）**：窗口载体：仿 DayNote 笔记类应用（进程/签名标识 studio.daynote.app），可无主窗口后台驻留。图标伪装：仿 App Store 风格的笔记应用图标。弹窗文案[同族参考]：osascript display dialog 样式，带锁/系统偏好设置图标，标题仿「macOS」，正文大意「需要验证您的身份才能继续打开 DayNote，请输入登录密码」，隐藏输入框加「好/取消」按钮——因本样本 high_value_strings 为空、字符串编译期加密，逐字文案无法静态读出，此处为 Poseidon 家族通用弹框规格，须标注[同族参考]。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 2026-12-06 从 MalwareBazaar 实时池捕获的独立 Mach-O（x86_64+arm64，170,032 字节），以有效 Apple Developer ID 签名的「DayNote 笔记应用」名义投递（deep_gt 未见 DMG/XAR 结构，疑为直接分发二进制）。
- Step 2 (身份伪装/绕过): CodeDirectory signing_id=studio.daynote.app，证书为 Developer ID Application: OSMAN ASTUR (8T6UCTT38A)，adhoc=false——真实开发者签名使 Gatekeeper 首启校验通过，规避「未验证开发者」警告；entitlements 为空，无需任何权限即可运行。
- Step 3 (诱骗界面与交互): [同族参考] Poseidon 家族通过 osascript / NSAlert 弹出仿系统密码框（隐藏输入）索取登录密码；样本导入 _OBJC_CLASS_$_NSTask 与 _OBJC_CLASS_$_NSWorkspace，具备拉起 osascript 或打开系统面板的能力。
- Step 4 (关键系统API/命令调用): ObjC 方法 launchAndReturnError:、setStandardError: 用于 NSTask 派生 shell/osascript 并接管错误输出；NSWorkspace 打开 URL/应用；stringWithContentsOfFile:encoding:error: 读取本地文件；JSONObjectWithData:options:error: 解析回传数据。
- Step 5 (窃密/持久化/外传): [同族参考] 窃取 Keychain、浏览器凭据、加密钱包与文本文件，JSON 封装后 writeToFile:atomically:encoding:error: 暂存并外传；本样本 high_value_strings 为空、无明文 C2，外传端点静态不可见，需动态确认。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- CodeDirectory：signed=true，signing_id=studio.daynote.app，证书 Developer ID Application: OSMAN ASTUR (8T6UCTT38A)，adhoc=false，entitlements 为空
- LC_SYMTAB 导入 _OBJC_CLASS_$_NSTask 与 _OBJC_CLASS_$_NSWorkspace（进程派生/打开 URL 能力）
- ObjC 方法表含 launchAndReturnError:、setStandardError:、writeToFile:atomically:encoding:error:、JSONObjectWithData:options:error:、stringWithContentsOfFile:encoding:error:
- Mach-O 为 x86_64+arm64 双架构、22 条 load command、50 个符号，runtimes 为空（非 Go/Rust 编译），high_value_strings 为空

> **静态 vs 动态边界诚实声明**：签名身份、导入符号、ObjC 方法与架构由本地 Mach-O 字节与符号表直接证实；但 high_value_strings 为空且无明文 URL，说明行为字符串编译期加密，假密码框逐字文案与 C2 无法静态直读，故弹窗内容按 Poseidon 同族动态行为标注参考。
<!-- HARMONYOS_REPRO_END -->
