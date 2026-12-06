---
title: "[sample] MacStealer_RustEguiHeartbreaker_6bdf42a5（7.53MB ARM64 Rust+egui自绘图形界面macOS窃密器heartbreaker）"
category: 密码框诱导
platform: macOS
family: Heartbreaker-RustStealer
sha256: 6bdf42a575d2daee3de2530161cb5b1fef6ca78b4abfa74f329d6b6c72890d18
archive_sha256: 60e0b8317583fa5700ed3fd4940e5827f493fb4259c68677c07f32f31052872d
first_seen: 2025-2026
parent_event: "[[[事件] Banshee macOS窃密器复用Apple XProtect加密算法规避检测]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\6bdf42a575d2daee3de2530161cb5b1fef6ca78b4abfa74f329d6b6c72890d18.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\6bdf42a575d2daee3de2530161cb5b1fef6ca78b4abfa74f329d6b6c72890d18.zip"
attack_surface: ["macos_self_drawn_egui_stealer", "macos_browser_credential_theft"]
coercion_mechanisms: ["custom_gpu_drawn_egui_interface"]
evasion_techniques: ["rust_arm64_egui_gpu_canvas_ui", "adhoc_heartbreaker_codesign", "launchd_persistence"]
solvable_layers: ["SG", "HSDR", "Tier2-OCR"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, Heartbreaker-RustStealer]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] MacStealer_RustEguiHeartbreaker_6bdf42a5（7.53MB ARM64 Rust+egui自绘图形界面macOS窃密器heartbreaker）

> **一句话核心结论**：7.53 MB Apple Silicon 原生 Rust 窃密器（Ad-Hoc 标识 `heartbreaker-e2c97a640967e3f6`），基于 GPU 即时模式绘图库 **`egui`** 自绘前端界面（无标准 AppKit 控件树），同时集成浏览器/钱包窃密与 LaunchAgents 驻留，直接印证端侧需要按需模态视觉/OCR（Tier-2）兜底自绘 UI。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `6bdf42a575d2daee3de2530161cb5b1fef6ca78b4abfa74f329d6b6c72890d18` |
| 威胁家族 / 平台 | **Heartbreaker-RustStealer** / macOS |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Banshee macOS窃密器复用Apple XProtect加密算法规避检测]] |
| 归档内文件名 / 体积 | `6bdf42a575d2daee3de2530161cb5b1fef6ca78b4abfa74f329d6b6c72890d18.macho` / `7,531,952` 字节 |
| 载荷形态 / 签名链 | `Mach-O arm64` / `Ad-Hoc 临时签名` (`id=heartbreaker-e2c97a640967e3f6`) |
| 静态行为特征命中 | `browser_or_wallet_theft, launchd_persist, remote_stage_fetch` |
| 本地样本实体路径 | [6bdf42a575d2daee3de2530161cb5b1fef6ca78b4abfa74f329d6b6c72890d18.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/6bdf42a575d2daee3de2530161cb5b1fef6ca78b4abfa74f329d6b6c72890d18.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\6bdf42a575d2daee3de2530161cb5b1fef6ca78b4abfa74f329d6b6c72890d18.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **自绘 GPU 界面框架实证**：二进制保留开发者路径 `/Users/saaaarwar/.cargo/registry/.../egui` 及 `emilk/egui` 与 `rerun-io` 依赖，链接 `AppKit`/`ApplicationServices`/`Carbon` 窗口承载层但交互元素完全由 GPU 自绘渲染，导致传统 macOS Accessibility 控件树无法直接读出其界面文案。
- **窃密与驻留能力**：同时命中 `browser_or_wallet_theft`、`launchd_persist` 与 `remote_stage_fetch`，Ad-Hoc 临时签名零开发者证书。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | Ad-Hoc `heartbreaker-*` ARM64 Rust 二进制含浏览器/钱包窃取与持久化特征 | **直接命中** |
| `HSDR` | 监测非浏览器进程访问凭据目录与写入 `LaunchAgents` | **直接命中** |
| `page-tagger` / `Tier2-OCR` | **诚实边界**：`egui` 自绘窗口缺失语义控件树，界面文本研判依赖按需截图视觉/OCR 补齐 | **Tier-2 视觉兜底** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_self_drawn_egui_stealer`, `macos_browser_credential_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`custom_gpu_drawn_egui_interface`
- **对抗规避手法（`evasion_techniques`）**：`rust_arm64_egui_gpu_canvas_ui`, `adhoc_heartbreaker_codesign`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `Tier2-OCR`
