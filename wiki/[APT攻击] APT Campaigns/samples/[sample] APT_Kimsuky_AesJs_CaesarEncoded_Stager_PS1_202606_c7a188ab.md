---
title: "朝鲜 Kimsuky APT 2026-06 轻量级过渡加载器（%TEMP%\aes.js 释放 + 凯撒混淆 -EncodedCommand 实样）"
type: sample_analysis
track: "APT攻击"
platform: "Windows"
family: "Kimsuky (Emerald Sleet)"
sha256: "c7a188ab266894b9e7835d44ae4f118cf45901794f7052d1234df3390c284f43"
first_seen: "2026-06-16"
source_pool: "live_malwarebazaar"
parent_event: "[APT] Kimsuky假冒Daily NK韩文媒体邮件诱开CHM触发Shortcut窃密.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c7a188ab266894b9\c7a188ab266894b9e7835d44ae4f118cf45901794f7052d1234df3390c284f43.ps1"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c7a188ab266894b9e7835d44ae4f118cf45901794f7052d1234df3390c284f43.zip"
attack_surface: ["Windows-PowerShell-JS-Stager", "APT-MultiStage-Loader"]
coercion_mechanisms: ["post-lure-staging-dropper"]
evasion_techniques: ["caesar-shift-10-14-cmd-args", "temp-aes-js-staging", "hidden-encodedcommand-spawn", "random-8char-artifact-generator"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# 朝鲜 Kimsuky APT 2026-06 轻量级过渡加载器（%TEMP%\aes.js 释放 + 凯撒混淆 -EncodedCommand 实样）

> **实测定位**：Wave 38 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `c7a188ab266894b9e7835d44ae4f118cf45901794f7052d1234df3390c284f43` |
| **原始交付文件名 / 归档** | `c7a188ab266894b9e7835d44ae4f118cf45901794f7052d1234df3390c284f43.ps1` |
| **归属家族 / 赛道** | `Kimsuky (Emerald Sleet)` / **APT攻击**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-06-16`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `5,047` 字节 |
| **本地落盘路径（永久留存）** | [c7a188ab266894b9e7835d44ae4f118cf45901794f7052d1234df3390c284f43.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c7a188ab266894b9/c7a188ab266894b9e7835d44ae4f118cf45901794f7052d1234df3390c284f43.ps1) |
| **本地归档路径** | [c7a188ab266894b9e7835d44ae4f118cf45901794f7052d1234df3390c284f43.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/c7a188ab266894b9e7835d44ae4f118cf45901794f7052d1234df3390c284f43.zip) |
| **父级事件档案** | [[[APT] Kimsuky假冒Daily NK韩文媒体邮件诱开CHM触发Shortcut窃密]] |

## 2. 核心发现摘要

2026-06-16 捕获的 5,047 字节朝鲜 **`Kimsuky`** 轻量级过渡加载脚本（`c7a188ab`），较 3 天后的 40 KB 全功能版 `e54f95f0` 更为紧凑，却采用完全同源的凯撒移位模板（`+10`/`+14`，其中 `Tuppqz` +14 移位实测解得 `Hidden`）。脚本生成随机 8 位文件名，通过 `%TEMP%es.js` 衔接脚本层加解密逻辑，并以 `-WindowStyle Hidden` + 拼接 `'-Encode'+'dComman'+'d'` 启动隐藏子进程执行加密主载荷。

## 3. 逆向与静态结构实证

- 同家族混淆器指纹：`($c-ge65-and$c-le90){[char](65+(($c-65+14)%26))}` 解码 `Tuppqz` 得 `Hidden`，与 `e54f95f0`、`dfef3646` 完整串联 2026 年 6 月中旬 Kimsuky 三日连续演进链。
- 跨引擎接力落地：释放 `$env:temp + 'es.js'` 引入 JavaScript 加密辅件，再以隐藏窗口 `-EncodedCommand` 派生下一阶段 PowerShell。
- 动态随机命名：内置 `Get-RandomName` 在字符池随机采样生成临时工作名，规避固定文件名检测。

## 4. 完整诱导与攻击链还原

前端鱼叉载体触发 5 KB 过渡脚本 -> 生成随机工作路径并释放 `%TEMP%es.js` -> 通过凯撒解混淆参数静默派生隐藏 `-EncodedCommand` PowerShell 子进程展开窃密与驻留。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-PowerShell-JS-Stager`, `APT-MultiStage-Loader`
- **诱导心理机制**：`post-lure-staging-dropper`
- **对抗逃逸特征**：`caesar-shift-10-14-cmd-args`, `temp-aes-js-staging`, `hidden-encodedcommand-spawn`, `random-8char-artifact-generator`
- **分层落地判定**：`SG` 同样以凯撒字符位移代码模板 + `'-Encode'+'dComman'+'d'` 切片特征秒级命中；`HSDR` 在 PowerShell 向 `%TEMP%` 写入 `.js` 并紧接派生隐藏 `-EncodedCommand` 子进程时阻断；`3B-Agent` 关联三日 Kimsuky 家族图谱高危告警。
