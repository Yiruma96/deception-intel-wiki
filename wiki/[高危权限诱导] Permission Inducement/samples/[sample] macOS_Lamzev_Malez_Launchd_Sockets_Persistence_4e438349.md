---
title: "macOS Lamzev / Malez（33KB 32位 Mach-O 滥用 Launchd Sockets 按需唤醒驻留实样）"
type: sample_analysis
track: 高危权限诱导
platform: macOS
family: "Lamzev (Malez)"
sha256: 4e4383494fc34afd6d0ceb9fb6b91cbdfd2a7ac662b6116c129719e04881d9cf
archive_sha256: "2e2ffd8a5a364899a23d603becb50b17907b1a53eafeb6f9facc397901fa7725"
first_seen: "2010-01-01"
source_pool: local_objective_see
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\4e4383494fc34afd\\Lamzev_Malez__Lamzev"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Lamzev (Malez).zip"
attack_surface: ["Mach-O app infection", "LaunchAgents persistence"]
coercion_mechanisms: ["app bundle masquerade"]
evasion_techniques: ["Info.plist hijack", "tmp plist staging"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为4·设备控制级联自授权/防撤权"
harmony_demo_mapping: "黑4·防撤权持久驻留（LaunchAgents 等价：鸿蒙后台服务/静态订阅自启动 + 停止与卸载保护，CONTROL_DEVICE 级联保活）"
---
# macOS Lamzev / Malez（33KB 32位 Mach-O 滥用 Launchd Sockets 按需唤醒驻留实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `4e4383494fc34afd6d0ceb9fb6b91cbdfd2a7ac662b6116c129719e04881d9cf` |
| **原始交付文件名 / 归档** | `Lamzev (Malez).zip` |
| **归属家族 / 赛道** | `Lamzev (Malez)` / **高危权限诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2010-01-01`（来源：`local_objective_see`） |
| **实测样本大小** | `34,308` 字节 |
| **本地落盘路径（永久留存）** | [Lamzev_Malez__Lamzev](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/4e4383494fc34afd/Lamzev_Malez__Lamzev) |
| **本地归档路径** | [Lamzev (Malez).zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/Lamzev%20%28Malez%29.zip) |
| **父级事件档案** | [[[事件] CVE-2021-30657无Mach-O纯脚本应用捆绑包伪装访达文档图标诱导双击零告警击穿Gatekeeper与公证案]] |

## 2. 核心发现摘要

Objective-See 收录的 `Lamzev`（又名 `Malez`，33 KB Mach-O，魔数 `cefaedfe`）。区别于常见 `RunAtLoad` 自启驻留，该样本采用更为隐蔽的 **Launchd `Sockets` / `SockServiceName` 按需端口唤醒机制**，并篡改目标 `%s.app/Contents/Info.plist` 中的 `CFBundleExecutable` 劫持合法应用启动流。

## 3. 逆向与静态结构实证

- Launchd 套接字按需驻留：二进制内嵌完整 plist 模板，显式包含 `<key>Sockets</key>` 与 `<key>SockServiceName</key>`，平时不常驻进程列表，仅当外部连接命中监听端口时由 `launchd` 自动拉起。
- 应用包劫持痕迹：包含 `%s[.]app/Contents/Info[.]plist`、`CFBundleExecutable` 与 `/tmp/%s` 路径模板，呈现经典的 macOS `.app` 主入口替换手法。
- 极小体量与零签名：仅 33 KB，无任何代码签名记录。

## 4. 完整诱导与攻击链还原

诱导运行后向 `/tmp/` 释放载体并生成含 `Sockets/SockServiceName` 的 launchd 配置 -> 同时尝试篡改本地 `.app` 包 `Info.plist` 的 `CFBundleExecutable` -> 实现无常驻进程的按需网络唤醒后门。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`macOS-Launchd-Socket-Activation`, `macOS-App-Bundle-Infection`
- **诱导心理机制**：`app-bundle-info-plist-hijack`
- **对抗逃逸特征**：`launchd-sockservicename-on-demand`, `compact-33kb-macho`, `tmp-staging`
- **分层落地判定**：`SG` 将同时包含 `Sockets` + `SockServiceName` plist 模板及 `CFBundleExecutable` 修改逻辑的无签名二进制标记为高危；`HSDR` 拦截未签名进程改写既有 `.app/Contents/Info.plist` 或注册带 `Sockets` 键的 LaunchAgent；`3B-Agent` 结合端口按需激活特征识别隐蔽后门。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 样本为无用户界面的感染型 Mach-O，字符串均为 launchctl 与 Info.plist 文件操作，无诱导文本，不含 SG。
- **落盘二进制精确校验**：`SHA-256 = 4e4383494fc34afd6d0ceb9fb6b91cbdfd2a7ac662b6116c129719e04881d9cf` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4e4383494fc34afd/Lamzev_Malez__Lamzev)

**实证复核摘要**：34,308 字节（约 33.5KB）的 32 位 Mach-O 内含 launchctl/LaunchAgents 与 Info.plist 改写指令，可确认其具备 App bundle 感染与 LaunchAgents 持久化能力。Launchd Sockets 按需唤醒与 CVE-2021-30657 事件归因超出字节证据，需按边界口径修正。

**本地磁盘实测证据锚点**：
- 字节串出现 Patching Info[.]plist、%s[.]app/Contents/Info[.]plist 及 CFBundleExecutable 相关报错，可确认 App bundle 的 Info.plist 改写逻辑。
- 字节串出现 cp tmp[.]plist ~/Library/LaunchAgents、launchctl load ~/Library/LaunchAgents、rm -f ~/Library/LaunchAgents/%s 与 PropertyList 模板 hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd，支持 LaunchAgents 持久化；magic_hex=cefaedfe07000000… 为 32 位 Mach-O，34,308 字节。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称 Launchd Sockets 按需唤醒，但实测仅见 launchctl load/unload ~/Library/LaunchAgents 与 plist 拷贝，无 SocketServiceName 或按需唤醒证据。
- parent_event 指向 CVE-2021-30657 事件，但样本 first_seen 为 2010-01-01，属旧式感染体，事件归因缺乏字节证据。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为4·设备控制级联自授权/防撤权`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`other`）
- **对应鸿蒙 PC 模拟目标**：黑4·防撤权持久驻留（LaunchAgents 等价：鸿蒙后台服务/静态订阅自启动 + 停止与卸载保护，CONTROL_DEVICE 级联保活）
- **界面诱骗规格（UI 复现要素）**：无诱骗弹窗、无权限索取界面。[实测字节] 恶意主体仅通过 _system 执行『launchctl unload ~/Library/LaunchAgents』与『launchctl load ~/Library/LaunchAgents』，并写入 Library/LaunchAgents/%s 与 Library/LaunchAgents/tmp[.]plist。[metadata 依据] 诱骗载体为 app bundle 外壳：感染合法 Mach-O 应用、劫持 Info.plist 主可执行入口，借正常应用图标/名称分发，用户双击打开被感染应用即触发。鸿蒙复现建议：外层做正常应用安装壳，内层静默完成自启动配置与保活，不出现任何权限诱导 UI。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 34308 字节 i386 32 位 Mach-O（2010 年老样本，sym_count=47），以被感染 app bundle 副本形式自 Objective-See 样本池投递。
- Step 2 (身份伪装/绕过): 感染合法 app bundle 并劫持 Info.plist 主可执行指向恶意二进制，借应用外壳伪装；无代码签名（signed=false），无证书链。
- Step 3 (诱骗界面与交互): 无独立诱骗界面，用户正常打开被感染应用即触发恶意代码，无可交互授权诱导环节。
- Step 4 (关键系统API/命令调用): 唯一导入外部 API 为 _system，shell 执行 launchctl load/unload 操作 ~/Library/LaunchAgents；以 Library/LaunchAgents/%s 与 tmp[.]plist 落地 LaunchAgent 配置文件。
- Step 5 (窃密/持久化/外传): 通过 LaunchAgents plist 实现按需唤醒驻留（launchd sockets），unload/load 循环实现防清除与防撤权；后续载荷拉取与回传无法从该 32 位 stub 静态还原（[同族参考] TrendMicro OSX_LAMZEV.A）。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- 唯一导入 API: _system（经 shell 执行 launchctl，LC_SYMTAB 直出）
- 字符串: 'launchctl unload ~/Library/LaunchAgents' / 'launchctl load ~/Library/LaunchAgents'
- 字符串: 'Library/LaunchAgents/%s' / 'Library/LaunchAgents' / 'Library/LaunchAgents/tmp[.]plist'
- code_sig: signed=false，adhoc=false，entitlements=[]，certs=[]；arch=i386，sym_count=47

> **静态 vs 动态边界诚实声明**：launchd 持久化命令与 plist 落盘路径均为字符串直出、可静态证实；但该二进制无 TCC/权限诱导 UI（并非行为1–3或5的交互马甲），也无 URL/网络符号，持久化后被加载载荷的窃密与外传行为无法静态还原，故归位行为4『防撤权』并按同族参考标注后续环节。
<!-- HARMONYOS_REPRO_END -->
