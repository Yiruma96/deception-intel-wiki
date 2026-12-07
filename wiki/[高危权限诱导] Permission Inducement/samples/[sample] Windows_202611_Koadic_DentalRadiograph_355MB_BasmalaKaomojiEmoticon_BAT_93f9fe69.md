---
type: sample-analysis
title: "Windows 2026-11 Koadic（首次入库后渗透 C2 框架）牙科 X 光片诱饵 Oral_Health_File_and_Radiograph.bat（3.55 MB 阿拉伯太斯米+颜文字 (⊙ω⊙)ヾ(⌐■_■)ノ 空宏膨胀实样）"
track: "高危权限诱导"
platform: "Windows"
family: "Koadic-KaomojiBasmala-BAT"
sha256: "93f9fe69ebf031a67061fc38b09450e34c14fcf6a284aa9a7bbe3e1248ac7e3a"
sample_date: "2026-11-30"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/93f9fe69ebf031a6/93f9fe69ebf031a67061fc38b09450e34c14fcf6a284aa9a7bbe3e1248ac7e3a.bat"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/93f9fe69ebf031a67061fc38b09450e34c14fcf6a284aa9a7bbe3e1248ac7e3a.zip"
parent_page: "[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["Windows-CMD-Batch-Crypter", "PostExploit-C2-Framework-Abuse"]
coercion_mechanisms: ["dental-clinic-oral-health-radiograph-medical-lure"]
evasion_techniques: ["arabic-basmala-ligature-chcp-envvar-evasion", "355mb-japanese-kaomoji-emoticon-envvar-bloat"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-11 Koadic（首次入库后渗透 C2 框架）牙科 X 光片诱饵 Oral_Health_File_and_Radiograph.bat（3.55 MB 阿拉伯太斯米+颜文字 (⊙ω⊙)ヾ(⌐■_■)ノ 空宏膨胀实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`Koadic-KaomojiBasmala-BAT` | 关联事件页：[[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `93f9fe69ebf031a67061fc38b09450e34c14fcf6a284aa9a7bbe3e1248ac7e3a` |
| **归档 SHA-256（MalwareBazaar）** | `93f9fe69ebf031a67061fc38b09450e34c14fcf6a284aa9a7bbe3e1248ac7e3a` |
| **原始样本名 / 格式 / 体积** | `Oral_Health_File_and_Radiograph.bat` / `bat` / `3,550,729` bytes |
| **捕获时间 / 家族标签** | `2026-11-30` / `Koadic` |
| **本地解压样本路径（永久留存）** | [93f9fe69ebf031a67061fc38b09450e34c14fcf6a284aa9a7bbe3e1248ac7e3a.bat](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/93f9fe69ebf031a6/93f9fe69ebf031a67061fc38b09450e34c14fcf6a284aa9a7bbe3e1248ac7e3a.bat) |
| **本地原始加密归档（永久留存）** | [93f9fe69ebf031a67061fc38b09450e34c14fcf6a284aa9a7bbe3e1248ac7e3a.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/93f9fe69ebf031a67061fc38b09450e34c14fcf6a284aa9a7bbe3e1248ac7e3a.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-11-30 实时捕获的 **全库首例开源 COM/JScript 后渗透框架 `Koadic`** 医疗行业定向鱼叉批处理 **`Oral_Health_File_and_Radiograph.bat`**（3.55 MB，冒充患者口腔健康档案与牙科 X 光影像直击诊所/医院前台）。该样本堪称 2026 年批处理空环境变量混淆的视觉奇观：首行以阿拉伯语连体字 **`﷽`（Basmala，全 Unicode 最宽单字符）** 拆分 `chcp.com 437`，随后向 `@echo off` 及整个 3.55 MB 脚本内灌入海量日本颜文字未定义环境变量 **`%(⊙ω⊙)ヾ^(⌐■_■)ノ(⊙ω⊙)(◕‿◕)┌( ಠ_ಠ)┘(⊙ω⊙)%`**！由于这些颜文字变量在 Windows 环境中均未定义，`cmd.exe` 将其全部折叠为空串并无缝启动 `Koadic` `mshta`/COM 后渗透代理！

### 实测字节级取证证据
- 阿拉伯连体字 `﷽` + 3.55 MB 颜文字空宏铁证：`(@chc^p%ﺼﮚﭫﯔﺹ^ﺼ%%ت﷽ﻁﭲ^سس%...[.]com 43^7)>nul&@ec%(⊙ω⊙)ヾ^(⌐■_■)ノ(⊙ω⊙)(◕‿◕)┌( ಠ_ಠ)┘(⊙ω⊙)%`（3,550,729 字节）。

## 3. 端到端诱骗与执行链条

向牙科诊所投递患者病历与 X 光片 `.bat` -> 3.55 MB 颜文字空宏撑破静态正则与文件体积阈值 -> `cmd.exe` 自动丢弃所有未定义颜文字宏执行 `Koadic` 植入内存远控。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 模拟 `cmd.exe` 预处理剥离所有未定义 `%...%` 宏与 `^` 转义字符并对超高密度颜文字/特殊符号膨胀 `.bat` 直接 100% 判黑；`HSDR` 阻断 `cmd.exe` 派生 `mshta`/`rundll32`/`powershell` 建立外连。
