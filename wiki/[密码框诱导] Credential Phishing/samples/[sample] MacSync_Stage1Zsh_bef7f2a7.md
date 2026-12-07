---
title: "[sample] MacSync_Stage1Zsh_bef7f2a7（2026-10-20 Base64+Gzip静态解码实证MaaS同源窃密模板）"
category: 密码框诱导
platform: macOS
family: MacSync
sha256: bef7f2a722bf846bc291fc68257e74e0a54384305d259160c607a9cd8daac958
first_seen: 2026-10-20
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\bef7f2a722bf846b\\bef7f2a722bf846bc291fc68257e74e0a54384305d259160c607a9cd8daac958.zsh"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\bef7f2a722bf846bc291fc68257e74e0a54384305d259160c607a9cd8daac958.zip"
attack_surface: ["macos_fileless_loader", "encoded_payload_eval"]
coercion_mechanisms: ["terminal_paste_lure"]
evasion_techniques: ["base64_gzip_heredoc", "eval_obfuscated_stage"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, 密码框诱导, MacSync]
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
harmony_demo_mapping: "黑1B：ArkWeb/Canvas 自绘假系统密码框（空文本对抗，绕过原生控件树），对应 ohos Web 覆盖层 + Canvas 自绘输入框，同样不产生 ArkUI 无障碍节点。"
---
# [sample] MacSync_Stage1Zsh_bef7f2a7（2026-10-20 Base64+Gzip静态解码实证MaaS同源窃密模板）

> **一句话核心结论**：2026-10-20 捕获的 MacSync Zsh 加载器（1,440 B），静态解码 `PAYLOAD_m109902004914320` 再次印证与 2026-09 MacStealer、2026-11 MacSync 完全同源的 `daemon_function` + `/tmp/osalogging.zip` 无文件窃密框架。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256 | `bef7f2a722bf846bc291fc68257e74e0a54384305d259160c607a9cd8daac958` |
| 威胁家族 / 平台 | **MacSync** / macOS |
| 捕获日期（MalwareBazaar） | `2026-10-20` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |
| 原始样本名 / 体积 | `stage1_bef7f2a722bf.zsh` / `1,440` 字节 |
| 本地样本实体路径 | [bef7f2a722bf846bc291fc68257e74e0a54384305d259160c607a9cd8daac958.zsh](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bef7f2a722bf846b/bef7f2a722bf846bc291fc68257e74e0a54384305d259160c607a9cd8daac958.zsh) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\bef7f2a722bf846b\bef7f2a722bf846bc291fc68257e74e0a54384305d259160c607a9cd8daac958.zsh`) |
| 本地加密归档包（密码 `infected`） | [bef7f2a722bf846bc291fc68257e74e0a54384305d259160c607a9cd8daac958.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/bef7f2a722bf846bc291fc68257e74e0a54384305d259160c607a9cd8daac958.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\bef7f2a722bf846bc291fc68257e74e0a54384305d259160c607a9cd8daac958.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **跨月份 MaaS 模板同源性铁证**：外层仅 23 行，以 `base64 -D | gunzip` 解包 `PAYLOAD_m109902004914320` 并 `eval` 执行；离线静态解码后露出完整 `daemon_function()`，先将标准输入/输出/错误全重定向至 `/dev/null` 静默后台化。
- **标准化配置与打包结构**：硬编码 C2 域 `tiftonroofing[.]com`、64 位十六进制 `token`、`api_key` 及固定暂存包路径 `/tmp/osalogging.zip`（与 Wave 9 剖析的 2026-09、2026-11 样本代码结构完全一致，实证 2026 年 macOS MaaS 已高度模板化）。
- **密码框诱骗衔接点**：远端拉取的动态 AppleScript 阶段负责弹出伪造系统密码输入框并以 `dscl` 校验口令有效性后打包钥匙串与浏览器数据回传。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 对外层 `base64 -D \| gunzip` + `eval` 结构递归解包后直接命中 `/tmp/osalogging.zip` 与 `daemon_function` 家族指纹 | **直接命中** |
| `HSDR` | 捕获终端/脚本管道拉起 `osascript` 密码框与 `/tmp/osalogging.zip` 归档外传 | **直接命中** |
| `3B-Agent` | 在上游 ClickFix 网页引导粘贴阶段即识别并阻断执行链 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_script_loader`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`clickfix_terminal_paste_delivery`
- **对抗规避手法（`evasion_techniques`）**：`base64_gzip_heredoc_wrapper`, `stdio_redirect_daemonization`, `remote_dynamic_applescript_memory_exec`
- **可解决分层（`solvable_layers`）**：`HSDR`, `3B-Agent`, `SG`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 样本仅为 1,440 B 的 zsh 加载器，无可读页面或 UI 文本，SG 缺乏判定对象。
- **落盘二进制精确校验**：`SHA-256 = bef7f2a722bf846bc291fc68257e74e0a54384305d259160c607a9cd8daac958` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bef7f2a722bf846b/bef7f2a722bf846bc291fc68257e74e0a54384305d259160c607a9cd8daac958.zsh)

**实证复核摘要**：样本为 1,440 B 全可打印 zsh 加载器，外层 base64/gzip+eval 已核验；内层载荷与 daemon/落盘路径停留在行为边界，MD 的假密码框链未被 ground_truth 证实，按口径归入 silent infostealer dropper 子轨。

**本地磁盘实测证据锚点**：
- 样本 1,440 B、printable_ratio=1.0，结构为 `base64 -D` heredoc + `gunzip` 后 `eval`，sha256 与 MD 一致
- 实测 urls=[]、ui_pwd_hits=[]、has_pwd_input=false，未命中任何 UI 密码框

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称内层实现 daemon_function 与 /tmp/osalogging.zip 落盘，ground_truth 仅见外层包装，无法核实
- 实测 urls=[] 且无密码输入命中，MD 的假密码框链未获字节层支持
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1B·自绘框架假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1B：ArkWeb/Canvas 自绘假系统密码框（空文本对抗，绕过原生控件树），对应 ohos Web 覆盖层 + Canvas 自绘输入框，同样不产生 ArkUI 无障碍节点。
- **界面诱骗规格（UI 复现要素）**：窗口载体：[同族参考] 与 idx=0 同源的 MaaS 模板 Stage1Zsh 变体，解压执行后弹出置顶自绘/原生密码窗；伪装：Apple 系统设置图标与深色遮罩；标题参考 'System Settings'；文案参考 'macOS needs your password to continue.'；控件：SecureTextField + 'OK' 主按钮，失焦/错误继续复弹；[静态边界] 本样本 gzip 载荷未解开，逐字文案非字节直出，仅为同族结构参考。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 档案记录为 terminal_paste_lure，用户将 zsh 命令粘贴进 Terminal 触发 Stage1 加载器（样本名 MacSync_Stage1Zsh）。
- Step 2 (身份伪装/绕过): '#!/bin/zsh' 脚本把 base64+gzip 载荷放入 heredoc PAYLOAD_m109902004914320，解码后 eval，规避落地文件检测。
- Step 3 (诱骗界面与交互): [同族参考] 后续 stage3 以 AppleScriptObjC/自绘 UI 弹置顶假系统密码框，诱导输入登录密码并循环校验。
- Step 4 (关键系统API/命令调用): 字节实证 base64 -D 与 gunzip 管道及 eval；内层 [同族参考] 预期调用 osascript/NSAlert/AppKit，并链接到 TCC 全盘访问引导。
- Step 5 (窃密/持久化/外传): [同族参考] 窃取 Keychain、浏览器与钱包数据后分片外传 C2（MD 自评与本批 deep_gt 未提供解密明文，属家族行为参考）。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- text_preview 逐字可见 'd30830=$(base64 -D <<'PAYLOAD_m109902004914320' | gunzip' 与结尾 'eval "$d30830"'。
- heredoc 首行 H4sIAK7q1WoA... 为 gzip 魔数 Base64 形态，证实二次压缩载荷。
- deep_gt 中 macho=null、dmg=null、xar_pkg=null、decrypted=[]，内层明文本次未静态解出。
- sha256 bef7f2a722bf846bc291fc68257e74e0a54384305d259160c607a9cd8daac958 与 pt_dossier 为 family_reference_only 匹配。

> **静态 vs 动态边界诚实声明**：loader 层字节完整可见（1440 字节纯 zsh），但档案自评的 deep_byte_verified 指其历史解码结论，本次 deep_gt 未附解密明文，故按铁律降级为 static_metadata_plus_beh_boundary；假密码框逐字文案与 TCC/窃密细节均标注 [同族参考]。
<!-- HARMONYOS_REPRO_END -->
