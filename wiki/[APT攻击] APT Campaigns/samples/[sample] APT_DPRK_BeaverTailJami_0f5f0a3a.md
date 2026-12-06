---
title: "[sample] APT_DPRK_BeaverTailJami_0f5f0a3a（朝鲜假面试冒充Jami视频客户端盗取login.keychain-db+自动pip装包downloader.py）"
category: APT攻击
platform: macOS
family: BeaverTail
sha256: 0f5f0a3ac843df675168f82021c24180ea22f764f87f82f9f77fe8f0ba0b7132
archive_sha256: 8ed5456b7c0fe10d7e4a5b9114207839bcd65f66729d63d89f2196150eeddcf0
first_seen: ObjectiveSee_Archive
parent_event: "[[[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\BeaverTail.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\BeaverTail.zip"
attack_surface: ["macos_trojanized_video_meeting_app", "macos_keychain_theft", "macos_browser_credential_theft"]
coercion_mechanisms: ["fake_job_interview_video_app_jami_lure"]
evasion_techniques: ["qt_or_native_video_app_masquerade", "auto_pip_install_requests_bootstrap", "hardcoded_ip_port1224_c2"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, BeaverTail]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] APT_DPRK_BeaverTailJami_0f5f0a3a（朝鲜假面试冒充Jami视频客户端盗取login.keychain-db+自动pip装包downloader.py）

> **一句话核心结论**：真实 Objective-See `BeaverTail.zip` 实测套件（21.3 MB，含冒充开源视频会议客户端的 `Jami` `0f5f0a3ac843` 与 Python 加载器 `downloader.py`），借“技术面试视频会议软件”诱饵落地，直取 `Keychains/login.keychain-db` 与浏览器钱包并外传至 `95[.]164[.]17[.]24:1224`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `0f5f0a3ac843df675168f82021c24180ea22f764f87f82f9f77fe8f0ba0b7132` |
| 归档包 SHA-256 / 体积 | `8ed5456b7c0fe10d7e4a5b9114207839bcd65f66729d63d89f2196150eeddcf0` / `21,294,939` 字节（含 `4` 项） |
| 威胁家族 / 平台 / 来源池 | **BeaverTail** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密]] |
| 归档内核心路径 | `BeaverTail/Jami` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `browser_or_wallet_theft, keychain_theft` |
| 本地实体归档路径（密码 `infect3d`） | [BeaverTail.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/BeaverTail.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\BeaverTail.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **假视频面试双载荷协同实证**：主程序 `Jami` 直接静态命中 `Keychains/login.keychain-db` 与 `browser_or_wallet_theft` 并硬编码 C2 `hxxp://95[.]164[.]17[.]24:1224`；配套 `downloader.py` 若本机缺失 `requests` 库则自动调用 `pip install requests` 自补依赖，完成与 InvisibleFerret 跨阶段衔接。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_trojanized_video_meeting_app`, `macos_keychain_theft`, `macos_browser_credential_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_job_interview_video_app_jami_lure`
- **对抗规避手法（`evasion_techniques`）**：`qt_or_native_video_app_masquerade`, `auto_pip_install_requests_bootstrap`, `hardcoded_ip_port1224_c2`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
