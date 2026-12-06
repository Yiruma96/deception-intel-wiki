---
title: "[sample] MacStealer_CloudflarePagesDMG_11110a44（1.07MB macOS DMG载体滥用Cloudflare Pages合法云托管拉取窃密载荷）"
category: 密码框诱导
platform: macOS
family: MacStealer-CFPagesDMG
sha256: 4073d22b2f894a68f4dd3f9cebb367d518e4a24e30f7ce8be849e6a355066a22
archive_sha256: 4073d22b2f894a68f4dd3f9cebb367d518e4a24e30f7ce8be849e6a355066a22
first_seen: Historical/LocalPool
parent_event: "[[[事件] 滥用Azure Blob与AWS S3及Cloudflare Pages合法云存储托管钓鱼登录页]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\11110a446c3d9be21e180834816f8ca67030347aa027f16ac08aaa64f02ab554.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\11110a446c3d9be21e180834816f8ca67030347aa027f16ac08aaa64f02ab554.zip"
attack_surface: ["macos_dmg_installer_lure", "macos_fake_password_dialog_chain"]
coercion_mechanisms: ["dmg_drag_or_right_click_gatekeeper_bypass"]
evasion_techniques: ["cloudflare_pages_legitimate_hosting", "dmg_container_obfuscation", "remote_stage_fetch"]
solvable_layers: ["HSDR", "SG", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacStealer-CFPagesDMG]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] MacStealer_CloudflarePagesDMG_11110a44（1.07MB macOS DMG载体滥用Cloudflare Pages合法云托管拉取窃密载荷）

> **一句话核心结论**：1.07 MB 真实在野 macOS `.dmg` 磁盘映像载体，将二阶段窃密下载端点托管于高信誉合法静态云服务 `*.pages[.]dev`（Cloudflare Pages），规避传统域名黑名单并在挂载运行后触发后续密码框与钥匙串窃取。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `4073d22b2f894a68f4dd3f9cebb367d518e4a24e30f7ce8be849e6a355066a22` |
| 归档包 SHA-256 / 体积 | `4073d22b2f894a68f4dd3f9cebb367d518e4a24e30f7ce8be849e6a355066a22` / `1,072,152` 字节（含 `1` 项） |
| 威胁家族 / 平台 / 来源池 | **MacStealer-CFPagesDMG** / macOS / `MalwareBazaar_LocalMac` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] 滥用Azure Blob与AWS S3及Cloudflare Pages合法云存储托管钓鱼登录页]] |
| 归档内核心路径 | `11110a446c3d9be21e180834816f8ca67030347aa027f16ac08aaa64f02ab554.dmg` |

| 静态命中行为特征 | `remote_stage_fetch` |
| 本地实体归档路径（密码 `infected`） | [11110a446c3d9be21e180834816f8ca67030347aa027f16ac08aaa64f02ab554.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/11110a446c3d9be21e180834816f8ca67030347aa027f16ac08aaa64f02ab554.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\11110a446c3d9be21e180834816f8ca67030347aa027f16ac08aaa64f02ab554.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **合法云平台滥用抗封禁**：静态提取出硬编码外联端点 `hxxps://tbgd7je99khvxjp6aciuqe0dewnjy2ldkihnqee6yebgom4t[.]pages[.]dev/4mjYQAKcQPICNJ5qGSWnmoy1WKNQ26N`，利用随机 48 位子域托管于 Cloudflare 官方 `pages.dev` 域名之下，使基于主域信誉的网关策略失效。
- **DMG 视觉诱导载体特征**：以 1.07 MB 紧凑 `.dmg` 镜像封装（典型 macOS 窃密器用于挂载自定义背景指引图、诱导用户将图标拖入 Terminal 或右键打开以绕过 Gatekeeper 拦截的标准形态）。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | DMG 镜像内嵌无合法公证脚本/载荷且指向高熵随机子域 `pages[.]dev` 远程拉取链路 | **直接命中** |
| `HSDR` | 监测挂载 `/Volumes/*` 目录下启动的进程向 `pages[.]dev` 拉取代码并执行假密码弹窗 | **直接命中** |
| `3B-Agent` | 对挂载 DMG 窗口中出现“右键打开/拖入终端”视觉指引与后续假系统密码框进行多模态阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_dmg_installer_lure`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`dmg_drag_or_right_click_gatekeeper_bypass`
- **对抗规避手法（`evasion_techniques`）**：`cloudflare_pages_legitimate_hosting`, `dmg_container_obfuscation`, `remote_stage_fetch`
- **可解决分层（`solvable_layers`）**：`HSDR`, `SG`, `3B-Agent`
