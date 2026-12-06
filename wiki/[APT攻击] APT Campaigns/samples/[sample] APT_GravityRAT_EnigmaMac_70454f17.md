---
title: "[sample] APT_GravityRAT_EnigmaMac_70454f17（区域APT伪装Enigma安全聊天工具PyInstaller跨平台macOS窃密木马）"
category: APT攻击
platform: macOS
family: GravityRAT
sha256: 70454f1794ee4626a9d70f58aa570bca14da1c40432a2dd1bec5f51b0efcc13f
archive_sha256: 238458ac297a29807c39d94e4dc2536e57269726e71f664b2d62c44344466a18
first_seen: Historical/LocalPool
parent_event: "[[[APT] FinSpy与GravityRAT商业及区域APT跨平台macOS监控与伪装聊天木马]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\GravityRAT.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\GravityRAT.zip"
attack_surface: ["macos_trojanized_chat_app", "macos_browser_credential_theft", "macos_apt_implant"]
coercion_mechanisms: ["fake_secure_messenger_enigma_lure", "tkinter_gui_decoy_app"]
evasion_techniques: ["pyinstaller_packaged_macho", "custom_sqlite_password_schema", "domain_specific_php_c2"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, GravityRAT]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] APT_GravityRAT_EnigmaMac_70454f17（区域APT伪装Enigma安全聊天工具PyInstaller跨平台macOS窃密木马）

> **一句话核心结论**：真实 Objective-See `GravityRAT.zip` 实测样本（`Enigma` `70454f1794ee`，17.0 MB），SpaceCobra 区域 APT 将木马封装为带 Tkinter 界面的安全加密聊天软件 `Enigma`（附反编译 `Enigma.py`），诱导安装后窃取浏览器凭据、密码库与本地文件回传 `download[.]enigma[.]net[.]in`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `70454f1794ee4626a9d70f58aa570bca14da1c40432a2dd1bec5f51b0efcc13f` |
| 归档包 SHA-256 / 体积 | `238458ac297a29807c39d94e4dc2536e57269726e71f664b2d62c44344466a18` / `17,006,974` 字节（含 `3` 项） |
| 威胁家族 / 平台 / 来源池 | **GravityRAT** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] FinSpy与GravityRAT商业及区域APT跨平台macOS监控与伪装聊天木马]] |
| 归档内核心路径 | `GravityRAT/Enigma/Enigma` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `app_data_harvest, browser_or_wallet_theft` |
| 本地实体归档路径（密码 `infect3d / infected`） | [GravityRAT.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/GravityRAT.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\GravityRAT.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **高仿真假安全聊天诱饵**：归档内含 17 MB PyInstaller 打包 macOS 可执行体 `Enigma` 及反编译 Python 2.7 源码 `Enigma.py`（调用 `Tkinter` 绘制真实聊天/登录界面降低受害者警觉）。
- **凭据窃取与定向回传端点**：静态检出 `browser_or_wallet_theft`、`app_data_harvest`、自建密码表结构 `password varchar(300) NOT NULL` 及硬编码回传接口 `hxxps://download[.]enigma[.]net[.]in/90954349.php`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 无签名 PyInstaller 伪装聊天应用内含浏览器凭据采集与非常规 `.net.in/*.php` 外传接口 | **直接命中** |
| `HSDR` | 监测聊天类第三方进程后台扫描浏览器密码库与用户文档目录 | **直接命中** |
| `3B-Agent` | 识破社交平台私信推荐“下载小众加密聊天软件 Enigma 沟通”的典型 APT 引流话术 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_trojanized_chat_app`, `macos_browser_credential_theft`, `macos_apt_implant`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_secure_messenger_enigma_lure`, `tkinter_gui_decoy_app`
- **对抗规避手法（`evasion_techniques`）**：`pyinstaller_packaged_macho`, `custom_sqlite_password_schema`, `domain_specific_php_c2`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
