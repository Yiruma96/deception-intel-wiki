---
title: "[sample] MacSync_Stage1Zsh_bef7f2a7（2026-10-20 Base64+Gzip静态解码实证MaaS同源窃密模板）"
category: 密码框诱导
platform: macOS
family: MacSync
sha256: bef7f2a722bf846bc291fc68257e74e0a54384305d259160c607a9cd8daac958
first_seen: 2026-10-20
parent_event: "[[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]]"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\bef7f2a722bf846b\bef7f2a722bf846bc291fc68257e74e0a54384305d259160c607a9cd8daac958.zsh"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\bef7f2a722bf846bc291fc68257e74e0a54384305d259160c607a9cd8daac958.zip"
attack_surface: ["macos_script_loader", "macos_fake_password_dialog_chain"]
coercion_mechanisms: ["clickfix_terminal_paste_delivery"]
evasion_techniques: ["base64_gzip_heredoc_wrapper", "stdio_redirect_daemonization", "remote_dynamic_applescript_memory_exec"]
solvable_layers: ["HSDR", "3B-Agent", "SG"]
tags: [实测在野样本, 个案逆向剖析, 密码框诱导, MacSync]
created: 2026-12-06
updated: 2026-12-06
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
