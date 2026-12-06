---
title: "[sample] BeaverTail_PreinstallSudo_247fdba5（朝鲜Contagious Interview .pkg preinstall脚本窃取缓存口令并sudo提权）"
category: APT攻击
platform: macOS
family: BeaverTail
sha256: 247fdba5fbfd076d9c530d937406aa097d6794b9af26bfc64bf6ea765ed51a50
first_seen: 2025-09-11
parent_event: "[[[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密]]"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\247fdba5fbfd076d\247fdba5fbfd076d9c530d937406aa097d6794b9af26bfc64bf6ea765ed51a50.sh"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\247fdba5fbfd076d9c530d937406aa097d6794b9af26bfc64bf6ea765ed51a50.zip"
attack_surface: ["macos_pkg_installer_script", "macos_cached_password_theft", "macos_sudo_privesc"]
coercion_mechanisms: ["fake_job_interview_pkg_installer", "prior_password_prompt_harvest_reuse"]
evasion_techniques: ["cached_env_file_password_exfil", "github_raw_stage2_hosting", "non_interactive_sudo_stdin_escalation"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, APT攻击, BeaverTail]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] BeaverTail_PreinstallSudo_247fdba5（朝鲜Contagious Interview .pkg preinstall脚本窃取缓存口令并sudo提权）

> **一句话核心结论**：2025-09-11 捕获的朝鲜 DPRK Contagious Interview（BeaverTail/FlexibleFerret）macOS `.pkg` 预安装脚本（404 B），读取前序假密码弹窗缓存于 `~/.myvars` 中的明文系统口令并 Base64 外传至 `172[.]86[.]93[.]139:3000/pawr/`，随即滥用该口令静默 `sudo` 提权执行托管于 GitHub 的二阶段载荷 `downx64.sh`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256 | `247fdba5fbfd076d9c530d937406aa097d6794b9af26bfc64bf6ea765ed51a50` |
| 威胁家族 / 平台 | **BeaverTail** / macOS |
| 捕获日期（MalwareBazaar） | `2025-09-11` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密]] |
| 原始样本名 / 体积 | `preinstall` / `404` 字节 |
| 本地样本实体路径 | [247fdba5fbfd076d9c530d937406aa097d6794b9af26bfc64bf6ea765ed51a50.sh](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/247fdba5fbfd076d/247fdba5fbfd076d9c530d937406aa097d6794b9af26bfc64bf6ea765ed51a50.sh) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\247fdba5fbfd076d\247fdba5fbfd076d9c530d937406aa097d6794b9af26bfc64bf6ea765ed51a50.sh`) |
| 本地加密归档包（密码 `infected`） | [247fdba5fbfd076d9c530d937406aa097d6794b9af26bfc64bf6ea765ed51a50.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/247fdba5fbfd076d9c530d937406aa097d6794b9af26bfc64bf6ea765ed51a50.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\247fdba5fbfd076d9c530d937406aa097d6794b9af26bfc64bf6ea765ed51a50.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **串联“假密码框 → 静默 root 提权”的实证切片**：脚本仅 9 行，首步加载用户主目录隐藏文件 `~/.myvars` 读取环境变量 `$MY_PASWOR`（由同一攻击链前序假面试/视频修复弹窗采集并写入），证实 macOS 密码框诱导不仅用于解密钥匙串，更直接服务于 APT 后渗透 root 提权。
- **双通道外传与合法代码托管投递**：先将口令经 Base64 编码后通过 HTTP POST 静默回传至硬编码 IP `172[.]86[.]93[.]139:3000/pawr/`，再以定制 User-Agent `206` 从 GitHub 仓库（`raw[.]githubusercontent[.]com/RominaMabelRamirez/dify/refs/heads/bai/api/downx64.sh`，借热门开源 AI 框架 `dify` 命名掩护）下载二阶段脚本至 `/var/tmp/downx64.sh`。
- **无交互 root 提权落地**：通过管道将窃得的 `$MY_PASWOR` 喂入 `sudo -S` 赋予可执行权限并后台以 root 身份启动二阶段载荷，全程不再触发任何系统提权弹窗。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | `.pkg` preinstall 脚本含读取 `~/.myvars` 口令外传至公网 IP 端口 + 从 GitHub raw 拉取 `/var/tmp/*.sh` + `sudo -S` 管道提权 | **直接命中** |
| `HSDR` | 监测安装器子进程向公网明文 IP 外传数据、写入 `/var/tmp/` 及非交互式 `sudo -S` 提权链 | **直接命中** |
| `3B-Agent` | 在前置假面试视频会议报错/安装器引导阶段阻断可疑 `.pkg` 安装与口令输入 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_pkg_installer_script`, `macos_cached_password_theft`, `macos_sudo_privesc`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_job_interview_pkg_installer`, `prior_password_prompt_harvest_reuse`
- **对抗规避手法（`evasion_techniques`）**：`cached_env_file_password_exfil`, `github_raw_stage2_hosting`, `non_interactive_sudo_stdin_escalation`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
