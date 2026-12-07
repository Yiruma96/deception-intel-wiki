---
title: "macOS 2026-12 VShell ARM64 后门（LaunchAgents/LaunchDaemons 双持久化 + TCC/Cookies 探测 + /tmp/zsh 隐匿实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: macOS
family: "VShell-macOS-Backdoor"
sha256: d7351b123902f7fc11a8823e2847707b199f5ae915f24a774cdb3d4a4b9a5ffe
first_seen: "2026-12-06"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\d7351b123902f7fc\\d7351b123902f7fc11a8823e2847707b199f5ae915f24a774cdb3d4a4b9a5ffe.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\d7351b123902f7fc11a8823e2847707b199f5ae915f24a774cdb3d4a4b9a5ffe.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["macOS Mach-O execution", "Security framework linkage"]
coercion_mechanisms: ["no verified coercion"]
evasion_techniques: ["low printable-ratio ARM64 binary", "minimal extracted strings"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "其他社工投递"
harmony_demo_mapping: "黑『静默后门』对照基线：无诱骗 UI 映射；鸿蒙侧演示无界面植入后的后台常驻（隐藏目录+自启动配置+系统信息/调试探测），用于验证『无权限诱导、无密码框』场景下的检测盲区"
---
# macOS 2026-12 VShell ARM64 后门（LaunchAgents/LaunchDaemons 双持久化 + TCC/Cookies 探测 + /tmp/zsh 隐匿实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `d7351b123902f7fc11a8823e2847707b199f5ae915f24a774cdb3d4a4b9a5ffe` |
| **归档 SHA-256（MalwareBazaar）** | `d7351b123902f7fc11a8823e2847707b199f5ae915f24a774cdb3d4a4b9a5ffe` |
| **原始文件名 / 类型** | `vshell_47_100_183_95_m64_d7351b123902.macho` / `macho`（`7,495,858` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `macOS` / `VShell-macOS-Backdoor` |
| **首次捕获日期 / 情报标签** | `2026-12-06` / `arm64, Mach-O, macho, macOS, op-2026-023, VShell` |
| **本地解包实样路径** | [d7351b123902f7fc11a8823e2847707b199f5ae915f24a774cdb3d4a4b9a5ffe.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/d7351b123902f7fc/d7351b123902f7fc11a8823e2847707b199f5ae915f24a774cdb3d4a4b9a5ffe.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d7351b123902f7fc\d7351b123902f7fc11a8823e2847707b199f5ae915f24a774cdb3d4a4b9a5ffe.macho`) |
| **本地原始加密归档路径** | [d7351b123902f7fc11a8823e2847707b199f5ae915f24a774cdb3d4a4b9a5ffe.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/d7351b123902f7fc11a8823e2847707b199f5ae915f24a774cdb3d4a4b9a5ffe.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d7351b123902f7fc11a8823e2847707b199f5ae915f24a774cdb3d4a4b9a5ffe.zip`) |
| **挂载父页面** | [[[APT] CloudMensis伪装macOS系统WindowServer探测十五项TCC隐私权限并持续截屏键盘监听]] |

## 2. 实样深度逆向摘要

2026-12-06 实时捕获的 7.49 MB Apple Silicon ARM64 Mach-O（`0xcffaedfe`）**`VShell` macOS 后门**（`vshell_47_100_183_95_m64`）。相较同日无持久化的精简内存版，本变种完整集成 `LaunchAgents` 与 `LaunchDaemons` 双层开机自启、macOS `Security.framework` 与 `TCC`/浏览器 `cookies` 探测，并将交互式反弹 Shell 与隐藏状态文件伪装在 **`/tmp/[.]%s`** 与 **`/tmp/zsh`** 路径下以规避常规进程与文件监控。

## 3. 二进制 / 静态结构硬证据

- **文件类型与大小**：`macho` / `7,495,858` 字节（Magic: `0xcffaedfe`）
- **关键静态/行为命中**：`launchagents, launchdaemons, tcc, cookies, bash, zsh`
- **提取网络指标（已去活）**：URL `hxxp://integerinvalidlogginglookup, hxxp://nginx[.]com/, hxxp://nginx[.]org/` | IP `1[.]1[.]1[.]1, 1[.]3[.]1[.]1, 2[.]2[.]1[.]1`
- 完整 ARM64 Mach-O 静态特征：链接 `/System/Library/Frameworks/Security.framework/Versions/A/Security`，符号串命中 `launchagents`、`launchdaemons`、`tcc`、`cookies`、`/tmp/[.]%s`、`/tmp/zsh`。
- 面向国内与跨境多平台云主机/办公 Mac 的 Go 远控体系：文件名直指回连节点 `47[.]100[.]183[.]95`（阿里云段），印证云上肉鸡中转模式。

## 4. 真实诱导与攻击链还原

经钓鱼下载/ClickFix 终端粘贴落地并剥离隔离属性 -> 启动后写 `LaunchAgents`/`LaunchDaemons` 持久化 -> 依托 `/tmp/zsh` 建立加密反向 Shell 并回传系统凭据与 Cookies。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对未公证 Go ARM64 Mach-O 含 `/tmp/[.]%s` + `LaunchAgents/LaunchDaemons` + `Security.framework` 特征静态告警；`HSDR` 在非官方应用写入 `LaunchAgents` 或由 `/tmp/` 派生交互式 `zsh` 时拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 可打印率仅 0.151、urls 为空且无 UI 文本，诱导内容不可静态验证，不能标 SG。
- **落盘二进制精确校验**：`SHA-256 = d7351b123902f7fc11a8823e2847707b199f5ae915f24a774cdb3d4a4b9a5ffe` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d7351b123902f7fc/d7351b123902f7fc11a8823e2847707b199f5ae915f24a774cdb3d4a4b9a5ffe.macho)

**实证复核摘要**：样本经哈希与 magic 校验为约 7.5MB（7,495,858 字节）的 macOS ARM64 Mach-O，但可打印率仅 0.151、可读串极少，VShell 家族、TCC 探测与诱导话术均无法静态证实。结论限于元数据与行为边界，需动态沙箱复核。

**本地磁盘实测证据锚点**：
- magic_hex=cffaedfe0c0000010000000002000000 表明为 ARM64 Mach-O；SHA-256 与 MD 一致；size=7,495,858，printable_ratio=0.151，binary_string_count=307，urls=[]、ui_pwd_hits=[]、has_pwd_input=false。
- 唯一 interesting_string 为 /System/Library/Frameworks/Security[.]framework/Versions/A/Security，仅能佐证系统安全框架引用，无法证明 TCC 探测或持久化行为。

**自查纠偏记录（较旧版报告修正项）**：
- 样本为静默 Mach-O 后门，字节中无权限诱导或密码 UI 证据；高危权限诱导归属仅由父事件与 MD 叙事支撑，ClickFix 类诱导无 URL 或文本佐证。
- MD 所述 TCC/Cookies 探测与 LaunchAgents 双持久化未在 307 条串中体现，VShell 家族身份亦无法静态确认。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`其他社工投递`
- **方案 A 归属赛道**：`其他用户行为诱骗`（细分类型：`rat_loader_dropper`）
- **对应鸿蒙 PC 模拟目标**：黑『静默后门』对照基线：无诱骗 UI 映射；鸿蒙侧演示无界面植入后的后台常驻（隐藏目录+自启动配置+系统信息/调试探测），用于验证『无权限诱导、无密码框』场景下的检测盲区
- **界面诱骗规格（UI 复现要素）**：无用户界面诱骗可还原。deep_gt 未提取到 NSAlert/osascript/窗口文案/权限引导字符串（objc_classes、objc_methods 均为空，仅 Go 符号）[静态实证]；样本为裸 arm64 Mach-O，投递诱饵（邮件/网页/假安装器）不在包内、无法静态还原。鸿蒙 Benchmark 建议按『无弹窗静默植入+后台常驻』基线建模，不虚构 UI。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口)：未知。样本仅为约 7.5MB 的 arm64 Mach-O（VShell 后门），无 DMG/PKG/脚本包装或诱饵文件 [静态边界]。
- Step 2 (身份伪装/绕过)：adhoc 签名 signing_id『a.out』，无证书、entitlements 为空；Go 符号随机化（_HkppQ3m7XG.rk9gtcC5、_Sn6U1S8AoU.(*oXbbPTK).SystemLogger 等）与 11199 符号的高混淆度对抗静态分析 [实测]。
- Step 3 (诱骗界面与交互)：无。样本内无任何用户交互、权限索取或密码弹窗字符串 [静态实证]。
- Step 4 (关键系统API/命令调用)：_execve 起子进程、_ptrace 调试/注入探测、_sysctl/_sysctlbyname 采集系统信息；字符串含 Library/LaunchAgents/ 与 Library/LaunchDaemons/ 自启动目录 [实测]。
- Step 5 (窃密/持久化/外传)：写 LaunchAgents/LaunchDaemons 实现开机自启（样本 MD 另记录 /tmp/zsh 隐匿与 TCC/Cookies 探测）；C2 地址/端口/密钥未在明文直出，VShell 框架的远控能力按 [同族动态行为参考] 标注；hxxp://nginx[.]com/、hxxp://nginx[.]org/ 为依赖库字符串噪声，非 C2 直证。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- code_sig：signed=true、adhoc=true、signing_id『a.out』、certs=[]、entitlements=[]（无开发者身份）
- api_symbols：_execve、_ptrace、_sysctl、_sysctlbyname；仅链接 CoreFoundation/Security，Go runtime 符号密集（11199 符号）
- high_value_strings：『Library/LaunchAgents/』、『Library/LaunchDaemons/』（双持久化目录）
- 混淆 Go 符号 _HkppQ3m7XG.rk9gtcC5、_Sn6U1S8AoU.(*oXbbPTK).SystemLogger、_zO_Gr3On.(*JDlXKCRU).SystemTime；sha256 d7351b123902f7fc11a8823e2847707b199f5ae915f24a774cdb3d4a4b9a5ffe

> **静态 vs 动态边界诚实声明**：持久化目录字符串、execve/ptrace/sysctl 调用与 adhoc『a.out』签名为符号表直证；但这是近乎无明文的 Go 后门，C2 地址、TCC/Cookies 探测实现与投递诱饵均无法静态还原（样本内亦无 UI），相关能力按 [同族动态行为参考]（VShell 框架公开能力+样本 MD 记录）标注，本样本不含用户诱骗环节。
<!-- HARMONYOS_REPRO_END -->
