---
title: "巴基斯坦 APT36（Transparent Tribe）2026-02 CrimsonRAT 极简快捷方式 LNK（start /MIN ~\mycsd.bat + shell32 图标实样）"
type: sample_analysis
track: "APT攻击"
platform: "Windows"
family: "APT36 (Transparent Tribe / CrimsonRAT)"
sha256: "94719581be164d57ce482f3759dbc40d772a6b469687b88036e3075cca784ea5"
first_seen: "2026-02-13"
source_pool: "live_malwarebazaar"
parent_event: "[APT] Transparent Tribe APT36监控招标邮件ISO镜像诱双击LNK落ObliqueRAT.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\94719581be164d57\94719581be164d57ce482f3759dbc40d772a6b469687b88036e3075cca784ea5.lnk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\94719581be164d57ce482f3759dbc40d772a6b469687b88036e3075cca784ea5.zip"
attack_surface: ["Windows-LNK-SiblingBat-Exec", "APT-SouthAsia-Defense-SpearPhishing"]
coercion_mechanisms: ["shell32-document-icon-masquerade"]
evasion_techniques: ["minimal-2.5kb-cmd-start-min-sibling-bat", "tilde-hidden-dir-mycsd-bat", "zero-network-ioc-in-lnk"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# 巴基斯坦 APT36（Transparent Tribe）2026-02 CrimsonRAT 极简快捷方式 LNK（start /MIN ~\mycsd.bat + shell32 图标实样）

> **实测定位**：Wave 42 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `94719581be164d57ce482f3759dbc40d772a6b469687b88036e3075cca784ea5` |
| **原始交付文件名 / 归档** | `94719581be164d57ce482f3759dbc40d772a6b469687b88036e3075cca784ea5.lnk` |
| **归属家族 / 赛道** | `APT36 (Transparent Tribe / CrimsonRAT)` / **APT攻击**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-02-13`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `2,535` 字节 |
| **本地落盘路径（永久留存）** | [94719581be164d57ce482f3759dbc40d772a6b469687b88036e3075cca784ea5.lnk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/94719581be164d57/94719581be164d57ce482f3759dbc40d772a6b469687b88036e3075cca784ea5.lnk) |
| **本地归档路径** | [94719581be164d57ce482f3759dbc40d772a6b469687b88036e3075cca784ea5.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/94719581be164d57ce482f3759dbc40d772a6b469687b88036e3075cca784ea5.zip) |
| **父级事件档案** | [[[APT] Transparent Tribe APT36监控招标邮件ISO镜像诱双击LNK落ObliqueRAT]] |

## 2. 核心发现摘要

2026-02-13 捕获的巴基斯坦关联 **`APT36`（Transparent Tribe）** 定向南亚国防与政企目标的 `CrimsonRAT` 前置快捷方式（2.5 KB，`94719581`）。LNK 本身不含任何网络地址或 PowerShell 代码，仅用 `shell32.dll` 伪装文档图标并执行极简命令 **`/c start /MIN ~\mycsd.bat`**（指向同级镜像/压缩包内的隐藏波浪号目录 `~\mycsd.bat`），借极低复杂度规避针对复杂 PowerShell LNK 的静态模型，再由同级批处理完成 `CrimsonRAT` 落地驻留。

## 3. 逆向与静态结构实证

- 极简零网络 IOC 快捷方式：参数仅 `/c start /MIN ~\mycsd.bat` 并指向 `%comspec%` / `cmd.exe` + `shell32.dll` 伪装文档图标，借波浪号隐藏子目录 `~\` 藏匿同包二阶段批处理与诱饵文档。
- 2026 APT36 多载体互补：与 Wave 36 `2025-10` 印巴边境主题散文注释 VBS（`d35f88dc`）共同呈现 APT36 在南亚防务渗透中“极简 ISO/LNK + 隐藏目录批处理”与“散文稀释 VBS”的双轨策略。

## 4. 完整诱导与攻击链还原

以国防招标/人事公文 ISO 或压缩包投递本 `.lnk` 及隐藏目录 `~\mycsd.bat` -> 双击以最小化无打扰模式触发 `~\mycsd.bat` -> 打开掩护文档并植入 `CrimsonRAT` 持续截屏、窃密与键盘记录。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-LNK-SiblingBat-Exec`, `APT-SouthAsia-Defense-SpearPhishing`
- **诱导心理机制**：`shell32-document-icon-masquerade`
- **对抗逃逸特征**：`minimal-2.5kb-cmd-start-min-sibling-bat`, `tilde-hidden-dir-mycsd-bat`, `zero-network-ioc-in-lnk`
- **分层落地判定**：`SG` 针对 `.lnk` 指向 `cmd.exe /c start /MIN ~\*.bat`（调用特殊符号隐藏子目录批处理）设立高危特征；`HSDR` 在 `explorer.exe` 通过快捷方式最小化拉起隐藏目录 `.bat` 并落盘 `.NET` 远控时拦截。
