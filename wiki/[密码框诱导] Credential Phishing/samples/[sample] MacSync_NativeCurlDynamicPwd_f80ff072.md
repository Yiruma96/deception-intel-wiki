---
title: "[sample] MacSync_NativeCurlDynamicPwd_f80ff072（8.9KB极简C原生MacSync加载器：实证/dynamic?txd=&pwd=传密换取二阶段脚本）"
category: 密码框诱导
platform: macOS
family: MacSync
sha256: f80ff072316e2d62490df743cbd5363bfb6ec5459409cc162d0602f7a1c607bb
archive_sha256: a6dff89c0831dd986663003470f909004afaa13698ca002672209e58f71c3a1a
first_seen: 2025-2026
parent_event: "[[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\f80ff072316e2d62490df743cbd5363bfb6ec5459409cc162d0602f7a1c607bb.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\f80ff072316e2d62490df743cbd5363bfb6ec5459409cc162d0602f7a1c607bb.zip"
attack_surface: ["macos_native_stealer_binary", "macos_fake_password_dialog_chain"]
coercion_mechanisms: ["native_dropper_to_dynamic_osascript_pwd_chain"]
evasion_techniques: ["ultra_compact_8_9kb_macho", "server_side_dynamic_stage2_with_pwd_param", "osalogging_zip_gate_upload"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacSync]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] MacSync_NativeCurlDynamicPwd_f80ff072（8.9KB极简C原生MacSync加载器：实证/dynamic?txd=&pwd=传密换取二阶段脚本）

> **一句话核心结论**：仅 8,936 字节的极简 x86_64 C/libcurl Mach-O 载荷，明文暴露 MacSync 后端协议三件套：`hxxps://%s/dynamic?txd=%s`、`hxxps://%s/dynamic?txd=%s&pwd=%s` 与 `hxxps://%s/gate`，直接实证攻击链如何将骗取的系统口令回传 C2 并换取定向钥匙串解密脚本。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `f80ff072316e2d62490df743cbd5363bfb6ec5459409cc162d0602f7a1c607bb` |
| 威胁家族 / 平台 | **MacSync** / macOS |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |
| 归档内文件名 / 体积 | `f80ff072316e2d62490df743cbd5363bfb6ec5459409cc162d0602f7a1c607bb.macho` / `8,936` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `无签名/脚本` (`id=N/A`) |
| 静态行为特征命中 | `macsync_osalogging_template, osascript, remote_stage_fetch` |
| 本地样本实体路径 | [f80ff072316e2d62490df743cbd5363bfb6ec5459409cc162d0602f7a1c607bb.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/f80ff072316e2d62490df743cbd5363bfb6ec5459409cc162d0602f7a1c607bb.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\f80ff072316e2d62490df743cbd5363bfb6ec5459409cc162d0602f7a1c607bb.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **完整协议交互实证**：仅 8.9 KB 无签名 Mach-O 链接 `libcurl.4.dylib`，静态即完整保留三个格式串端点：首次请求 `/dynamic?txd=%s` 拉取无文件假密码框 AppleScript；采集到受害者开机密码后二次请求 `/dynamic?txd=%s&pwd=%s` 将口令上送服务端并获取针对性窃密指令；最终经 `/gate` 回传 `/tmp/osalogging.zip`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 9 KB 无签名 Mach-O 含 `/dynamic?txd=%s&pwd=%s` + `/gate` + `osascript` + `osalogging.zip` 绝对家族指纹 | **直接命中** |
| `HSDR` | 捕获极简进程调用 `osascript` 弹窗并向 `/dynamic` 与 `/gate` 发起外联 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`native_dropper_to_dynamic_osascript_pwd_chain`
- **对抗规避手法（`evasion_techniques`）**：`ultra_compact_8_9kb_macho`, `server_side_dynamic_stage2_with_pwd_param`, `osalogging_zip_gate_upload`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
