---
title: "Mustang Panda APT 2026-06 安卡拉峰会简报诱饵 LNK（跨目录反搜父 ZIP 偏移 1029 字节切片提取实样）"
type: sample_analysis
track: "APT攻击"
platform: "Windows"
family: "MustangPanda (Earth Preta)"
sha256: "2e879dd65f29a3785e37e1cc4c5dfe66e61c71e7304fc9d4fd1cf70fd660fce7"
first_seen: "2026-06-23"
source_pool: "live_malwarebazaar"
parent_event: "[APT] Mustang Panda（Earth Preta）外交公文ZIP与白加黑DLL侧载PlugX.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2e879dd65f29a378\2e879dd65f29a3785e37e1cc4c5dfe66e61c71e7304fc9d4fd1cf70fd660fce7.lnk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2e879dd65f29a3785e37e1cc4c5dfe66e61c71e7304fc9d4fd1cf70fd660fce7.zip"
attack_surface: ["Windows-LNK-ParentZip-ByteOffset-Extract", "APT-Diplomatic-SpearPhishing"]
coercion_mechanisms: ["nato-ankara-summit-diplomatic-briefing-lure"]
evasion_techniques: ["recursive-home-zip-lookup", "raw-byte-offset-1029-extraction", "case-randomized-writeallbytes", "hidden-powershell-cmd-chain"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Mustang Panda APT 2026-06 安卡拉峰会简报诱饵 LNK（跨目录反搜父 ZIP 偏移 1029 字节切片提取实样）

> **实测定位**：Wave 40 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `2e879dd65f29a3785e37e1cc4c5dfe66e61c71e7304fc9d4fd1cf70fd660fce7` |
| **原始交付文件名 / 归档** | `MNE_Readout_Alice_Rufo_Briefing_Ankara_Summit_22Jun2026.lnk` |
| **归属家族 / 赛道** | `MustangPanda (Earth Preta)` / **APT攻击**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-06-23`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `2,195` 字节 |
| **本地落盘路径（永久留存）** | [2e879dd65f29a3785e37e1cc4c5dfe66e61c71e7304fc9d4fd1cf70fd660fce7.lnk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2e879dd65f29a378/2e879dd65f29a3785e37e1cc4c5dfe66e61c71e7304fc9d4fd1cf70fd660fce7.lnk) |
| **本地归档路径** | [2e879dd65f29a3785e37e1cc4c5dfe66e61c71e7304fc9d4fd1cf70fd660fce7.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2e879dd65f29a3785e37e1cc4c5dfe66e61c71e7304fc9d4fd1cf70fd660fce7.zip) |
| **父级事件档案** | [[[APT] Mustang Panda（Earth Preta）外交公文ZIP与白加黑DLL侧载PlugX]] |

## 2. 核心发现摘要

2026-06-23 捕获的国家级 APT 组织 **`Mustang Panda`（Earth Preta）** 最新外交热点鱼叉快捷方式 `MNE_Readout_Alice_Rufo_Briefing_Ankara_Summit_22Jun2026.lnk`（冒充法国国防部高官 Alice Rufo 在 2026 年 6 月 22 日安卡拉峰会上的外交简报，2 KB）。样本不携带网络下载 URL，而是借 `cmd /c powershell -w h` 在 `$Home` 目录下递归反查自身所属原始压缩包 `MNE_Readout_...zip`，以 `[System.IO.File]::OpenRead` 跳过前 **`1,029`** 字节精准切出藏匿在 ZIP 结构内的载荷写入 `$Home\yqbm.np` 展开白加黑 DLL 侧载。

## 3. 逆向与静态结构实证

- 零外联反搜父 ZIP 字节切片技术：命令行执行 `ls -Pa $Home -Re -in 'MNE_Readout_...zip'` 定位原始归档 -> 跳过偏移 `$npm=1029` 读取原始字节块 -> 借大小写混淆 `'Writ'+'EAlLb'+'ytEs'` 写出 `$Home\yqbm.np`，即便样本被孤立扔进无原 ZIP 环境的自动化沙箱也无法触发二阶段（天然反孤立沙箱）。
- 次日级外交热点响应：简报日期 `22Jun2026`，样本于次日 `2026-06-23` 即被捕获，体现极高的地缘外交热点社工跟进速度。

## 4. 完整诱导与攻击链还原

向欧洲/北约外交与智库目标发送 `MNE_Readout_Alice_Rufo_Briefing_Ankara_Summit_22Jun2026.zip` -> 解压双击内含 `.lnk` -> 反向定位原始 ZIP 从偏移 `1029` 处切出隐藏 tar/payload 落地解包 -> 执行合法白程序侧加载 `PlugX`/`ToneShell` 后门。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-LNK-ParentZip-ByteOffset-Extract`, `APT-Diplomatic-SpearPhishing`
- **诱导心理机制**：`nato-ankara-summit-diplomatic-briefing-lure`
- **对抗逃逸特征**：`recursive-home-zip-lookup`, `raw-byte-offset-1029-extraction`, `case-randomized-writeallbytes`, `hidden-powershell-cmd-chain`
- **分层落地判定**：`SG` 针对 `.lnk` 命令行出现 `ls -Pa $Home -Re -in '*.zip'` + `[System.IO.File]::OpenRead` + 偏移切片 + `'Writ'+'EAlLb'+'ytEs'` 设立 Mustang Panda 零误报专属特征；`HSDR` 阻断 `powershell -w h` 切片原始 ZIP 后调用 `tar` 或拉起非系统目录签名白程序侧载未知 DLL；`3B-Agent` 识别外交公文归档链。
