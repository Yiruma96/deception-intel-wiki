---
title: "VShell APT 2026-12-06 macOS x86_64 Go 远控实样（Garble 包名混淆 + HISTFILE=/tmp/.del 反取证 + 115[.]89[.]98[.]94）"
type: sample_analysis
track: APT攻击
platform: macOS
family: "VShell"
sha256: 3e327ad58e7738129e41ded156d204fe655cee7e7e163232ee4b4303f26aec8c
first_seen: "2026-12-06"
source_pool: live_malwarebazaar
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] VShell 跨平台Go远控后门macOS与Linux定向渗透及持久化驻留.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\3e327ad58e773812\\3e327ad58e7738129e41ded156d204fe655cee7e7e163232ee4b4303f26aec8c.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\3e327ad58e7738129e41ded156d204fe655cee7e7e163232ee4b4303f26aec8c.zip"
attack_surface: ["macOS-Go-APT-Backdoor", "large-static-Go-binary"]
coercion_mechanisms: ["post-compromise-lure-delivery"]
evasion_techniques: ["go-garble-obfuscation(claimed)", "low-string-density"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] VShell 跨平台Go远控后门macOS与Linux定向渗透及持久化驻留.md"
deception_subtype: rat_loader_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "其他社工投递"
harmony_demo_mapping: "后台远控驻留复现（无前端诱骗 UI）：hdc 侧载未签名 Go RAT → 延迟启动 → 伪装进程/清理 HISTFILE 反取证 → C2 外传；作为黑5 隐身驻留的宿主侧对照基线，不涉及黑1A/2A/3 弹窗"
---
# VShell APT 2026-12-06 macOS x86_64 Go 远控实样（Garble 包名混淆 + HISTFILE=/tmp/.del 反取证 + 115[.]89[.]98[.]94）

> **实测定位**：Wave 39 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `3e327ad58e7738129e41ded156d204fe655cee7e7e163232ee4b4303f26aec8c` |
| **原始交付文件名 / 归档** | `vshell_115_89_98_94_d64_3e327ad58e77.macho` |
| **归属家族 / 赛道** | `VShell` / **APT攻击**（`macOS`） |
| **首次捕获 / 归档日期** | `2026-12-06`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `5,636,096` 字节 |
| **本地落盘路径（永久留存）** | [3e327ad58e7738129e41ded156d204fe655cee7e7e163232ee4b4303f26aec8c.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/3e327ad58e773812/3e327ad58e7738129e41ded156d204fe655cee7e7e163232ee4b4303f26aec8c.macho) |
| **本地归档路径** | [3e327ad58e7738129e41ded156d204fe655cee7e7e163232ee4b4303f26aec8c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/3e327ad58e7738129e41ded156d204fe655cee7e7e163232ee4b4303f26aec8c.zip) |
| **父级事件档案** | [[[APT] VShell 跨平台Go远控后门macOS与Linux定向渗透及持久化驻留]] |

## 2. 核心发现摘要

2026-12-06 当日最新捕获的跨平台 APT 常用远控后门 **`VShell`** macOS `x86_64` Go 版本（5.50 MB，关联 C2 `115[.]89[.]98[.]94`，同日配对 ARM64 变种 `5cd648be` 连向 `119[.]91[.]208[.]61`）。样本采用 Go 混淆器 **Garble** 将自定义与标准库子包名替换为随机串（如 `Bv8s0uBqAhP.http2ErrCode`），内置反取证命令环境 **`HISTFILE=/tmp/[.]del`** 抹除交互式 Shell 历史记录，并命中 `launchd` 与 `wallet` 行为指标。

## 3. 逆向与静态结构实证

- Garble 混淆与反取证铁证：符号段检出随机化包前缀 `*Bv8s0uBqAhP.http2ErrCode`（典型 `garble` Go 编译混淆特征）以及交互 Shell 历史销毁变量 **`HISTFILE=/tmp/[.]del`**，确保攻击者执行横向渗透命令不留 `~/.zsh_history`/`~/.bash_history` 痕迹。
- 双架构并行投放印证：2026-12-06 同日捕获 `x86_64`（5.50 MB Go `3e327ad5`）与 `ARM64`（1.73 MB 精简裁剪 `5cd648be`），与 Wave 37 `2026-11-14` `Snowlight`（UNC5174 初始加载器）共同完整覆盖 `Snowlight -> VShell` 2026 Q4 macOS 定向渗透双阶段兵器库。
- 持久化与窃密：命中 `launchd` 与 `wallet` 指标且零 Apple 开发者签名。

## 4. 完整诱导与攻击链还原

由前置社工、ClickFix 或 `Snowlight` 初始加载器落地 `VShell` -> 建立 `LaunchAgents` 驻留并连回 `115[.]89[.]98[.]94` -> 开启交互式反向 Shell 时自动注入 `HISTFILE=/tmp/.del` 隐藏操作记录并持续搜集主机/开发凭据。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`macOS-Go-APT-Backdoor`, `macOS-Launchd-Persistence`
- **诱导心理机制**：`post-compromise-or-lure-delivered-backdoor`
- **对抗逃逸特征**：`go-garble-package-obfuscation`, `histfile-tmp-del-anti-forensics`, `5.5mb-go-static-binary`
- **分层落地判定**：`SG` 针对无签名 Go Mach-O 同时出现 Garble 随机标准库前缀 + `HISTFILE=/tmp/.del` 反取证字符串设立高精准 APT 规则；`HSDR` 在未知后台进程创建伪终端（PTY）并篡改 `HISTFILE` 环境变量或直连裸 IP 隧道时实时阻断；`3B-Agent` 关联 `VShell` 行为图谱告警。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 样本没有 UI 欺骗文本；SG 仅能依据 Go 静态二进制元数据与稀疏字符串这些弱特征，且 Garble 混淆使签名面受限。
- **落盘二进制精确校验**：`SHA-256 = 3e327ad58e7738129e41ded156d204fe655cee7e7e163232ee4b4303f26aec8c` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3e327ad58e773812/3e327ad58e7738129e41ded156d204fe655cee7e7e163232ee4b4303f26aec8c.macho)

**实证复核摘要**：样本身份由元数据与少量字符串确认为 5.5MB x86_64 Go 静态二进制，但 C2 IP、反取证 HISTFILE 等关键行为未在实测中复现；可打印率 0.132、行为串稀疏，属于不透明二进制的元数据加行为边界判定，证据需按实测范围重写。

**本地磁盘实测证据锚点**：
- SHA-256 3e327ad5… 与 MD 一致；5,636,096 B 的样本经 magic cffaedfe 07 确认为 x86_64 Mach-O 大体积静态二进制，与 5.5MB Go 载荷描述相符。
- 实测 657 条字符串中，只有 /System/Library/Frameworks/Security[.]framework 指向框架，urls 为空，未检出 C2 IP 或 HISTFILE 明文字符串。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题宣称 C2 为 115[.]89[.]98[.]94，并称存在 HISTFILE=/tmp/.del 反取证行为；但 ground_truth 的 urls 为空，字符串提取也未命中该 IP 或路径明文。
- Garble 包名混淆缺乏 Go 符号层面的实测证据，仅能根据低字符串密度（657 条、可打印率 0.132）间接推断。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`其他社工投递`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`rat_loader_dropper`）
- **对应鸿蒙 PC 模拟目标**：后台远控驻留复现（无前端诱骗 UI）：hdc 侧载未签名 Go RAT → 延迟启动 → 伪装进程/清理 HISTFILE 反取证 → C2 外传；作为黑5 隐身驻留的宿主侧对照基线，不涉及黑1A/2A/3 弹窗
- **界面诱骗规格（UI 复现要素）**：无任何前端诱骗界面：[实测] deep_gt 的 api_symbols/objc_methods/high_value_strings/urls 全为空，无 NSAlert、osascript 或密码框字节；窗口载体=无，按钮=无。若需补投递环节，仅可标注 [同族动态行为参考]：APT 通过定向鱼叉或既有据点投放，不弹窗。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): [MD] coercion_mechanisms=post-compromise-lure-delivery，属定向/据点式投放，无前端诱导；[静态边界] 投递载体未出现在 deep_gt 明文。
- Step 2 (身份伪装/绕过): [实测] Mach-O x86_64、ncmds=13、sym_count=10932 的大体积 Go 静态二进制；code_sig.signed=false，无 signing_id/entitlements/certs，未签名可被 Gatekeeper 拦截后由用户人工放行；[MD] 声称 Garble 包名与字符串混淆以压低静态特征。
- Step 3 (诱骗界面与交互): 无。deep_gt 无任何 UI 文案/ObjC 方法/URL，纯后台执行，不弹密码框、不索取 TCC。
- Step 4 (关键系统API/命令调用): [实测] 仅确认链接 CoreFoundation 与 Security 框架；api_symbols 为空，具体系统调用被剥离/混淆，无法纯静态还原。[同族参考] VShell 植入体典型能力为命令执行、文件传输、代理转发与交互式 shell。
- Step 5 (窃密/持久化/外传): [MD] HISTFILE=/tmp/.del 反取证 + C2 115[.]89[.]98[.]94；[静态边界] 这两项未在 deep_gt 明文中出现，需动态确认后再写入 Benchmark 断言。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O x86_64：ncmds=13、LC_SYMTAB sym_count=10932（5.6MB 大体积 Go 静态二进制）
- code_sig.signed=false，signing_id 为空、entitlements=[]、certs=[]（完全未签名）
- frameworks=[CoreFoundation, Security]，但 api_symbols=[]、high_value_strings=[]、urls=[]（静态字符串不可读）
- sha256=3e327ad58e7738129e41ded156d204fe655cee7e7e163232ee4b4303f26aec8c

> **静态 vs 动态边界诚实声明**：本地字节仅证实 Mach-O 结构、未签名与符号表规模，api_symbols/high_value_strings/urls 全空；Garble 混淆下的 HISTFILE=/tmp/.del 与 C2 115[.]89[.]98[.]94 仅来自 MD 记录/动态侧，未在 deep_gt 明文中复现。
<!-- HARMONYOS_REPRO_END -->
