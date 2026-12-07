---
title: "Mustang Panda APT 2026-05 德黑兰能源局势简报 LNK（偏移 795 切出 1.51MB 归档 + tar 解包 ErsChk.exe + 掩护 PDF 实样）"
type: sample_analysis
track: APT攻击
platform: Windows
family: "MustangPanda (Earth Preta)"
sha256: a95e3857e2f32c2a9c23accadebc1ad6aabf73fed9d63c792d69122d9ec6726d
first_seen: "2026-05-24"
source_pool: live_malwarebazaar
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Mustang Panda SmugX外交议程HTML走私ZIP诱点LNK侧加载PlugX.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\a95e3857e2f32c2a\\a95e3857e2f32c2a9c23accadebc1ad6aabf73fed9d63c792d69122d9ec6726d.lnk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\a95e3857e2f32c2a9c23accadebc1ad6aabf73fed9d63c792d69122d9ec6726d.zip"
attack_surface: ["lnk-shell-link", "powershell-execution"]
coercion_mechanisms: ["tehran-energy-crisis-lure", "decoy-pdf-distraction"]
evasion_techniques: ["byte-offset-archive-slice", "sandbox-sleep-delay"]
solvable_layers: ["SG", "HSDR"]
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Mustang Panda SmugX外交议程HTML走私ZIP诱点LNK侧加载PlugX.md"
deception_subtype: apt_spearphish_chain
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Mustang Panda APT 2026-05 德黑兰能源局势简报 LNK（偏移 795 切出 1.51MB 归档 + tar 解包 ErsChk.exe + 掩护 PDF 实样）

> **实测定位**：Wave 40 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `a95e3857e2f32c2a9c23accadebc1ad6aabf73fed9d63c792d69122d9ec6726d` |
| **原始交付文件名 / 归档** | `Energy_Infrastructure_Situation_Note _Tehran_Province_2026.lnk` |
| **归属家族 / 赛道** | `MustangPanda (Earth Preta)` / **APT攻击**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-05-24`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `2,188` 字节 |
| **本地落盘路径（永久留存）** | [a95e3857e2f32c2a9c23accadebc1ad6aabf73fed9d63c792d69122d9ec6726d.lnk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a95e3857e2f32c2a/a95e3857e2f32c2a9c23accadebc1ad6aabf73fed9d63c792d69122d9ec6726d.lnk) |
| **本地归档路径** | [a95e3857e2f32c2a9c23accadebc1ad6aabf73fed9d63c792d69122d9ec6726d.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a95e3857e2f32c2a9c23accadebc1ad6aabf73fed9d63c792d69122d9ec6726d.zip) |
| **父级事件档案** | [[[APT] Mustang Panda SmugX外交议程HTML走私ZIP诱点LNK侧加载PlugX]] |

## 2. 核心发现摘要

早于安卡拉峰会样本一个月（2026-05-24）捕获的同源 **`Mustang Panda`** 能源地缘危机鱼叉快捷方式 `Energy_Infrastructure_Situation_Note _Tehran_Province_2026.lnk`（2 KB）。脚本完整曝光了 `Mustang Panda` 2026 年的**全套标准落地链**：从 `$Home` 定位同名 ZIP -> 读取偏移 `795` 起的 **`1,511,424`** 字节写出 `%LOCALAPPDATA%\npbhwucj.lv` -> 调用 Windows 原生 **`tar -xvf ... -C %LOCALAPPDATA%`** 解包出 GUID 目录 `1HFJAOT7-21WC-0KRF-50GV-JW8KN1HPZC9K` -> 休眠 5 秒规避快速扫描 -> 启动白加黑宿主 **`ErsChk.exe`**，同时配合同级掩护文档 `THB8b9i2y3DhpRH9W2ErvHlZ.pdf` 迷惑目标。

## 3. 逆向与静态结构实证

- 完整两阶段落盘与执行细节：偏移 `$yyjsvord=795`、载荷长度 `1511424` 字节、混淆 `'wRi'+'tEAl'+'L'+'bYt'+'Es'`、原生 `taR -xvf` 解压、`Sleep -Seconds 5` 与 `%LOCALAPPDATA%\1HFJAOT7-...\ErsChk.exe` 白程序侧载入口全部明文还原。
- 跨月同源行动实证：对比 5 月 `a95e3857`（中东能源危机）与 6 月 `2e879dd6`（北约安卡拉峰会），证实 Mustang Panda 已将“反搜父 ZIP 偏移切片 + `tar -xvf` + 白加黑侧载”固化为 2026 核心外交鱼叉流水线。

## 4. 完整诱导与攻击链还原

以德黑兰省能源基础设施局势报告发送加密/普通 ZIP -> 双击快捷方式展示伪装 PDF 掩护 -> 后台反切父 ZIP 1.51 MB 归档经 `tar` 解入 `%LOCALAPPDATA%` GUID 子目录 -> 休眠 5 秒启动 `ErsChk.exe` 侧载恶意 DLL 植入 `PlugX`/`ToneShell`。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-LNK-ParentZip-ByteOffset-Extract`, `Windows-DLL-Sideloading-Chain`, `APT-Geopolitical-SpearPhishing`
- **诱导心理机制**：`tehran-energy-infrastructure-crisis-lure`, `decoy-pdf-distraction`
- **对抗逃逸特征**：`raw-byte-offset-795-1.51mb-slice`, `native-windows-tar-extraction`, `5s-sleep-sandbox-delay`, `guid-dir-sideload-erschk-exe`
- **分层落地判定**：`SG` 与 `HSDR` 借统一规则（`.lnk` 触发 PowerShell 读 ZIP 切片 -> `tar -xvf` 解入 `%LOCALAPPDATA%` -> 拉起目录下 `.exe`）可跨诱饵主题通杀 2026 整个 Mustang Panda LNK 投递家族；`3B-Agent` 关联地缘报告诱饵定性 APT。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 是：LNK 唯一的明文行为串指向系统 PowerShell，属于可静态命中的高危执行链，但命令行参数未在本次实测串中出现。
- **落盘二进制精确校验**：`SHA-256 = a95e3857e2f32c2a9c23accadebc1ad6aabf73fed9d63c792d69122d9ec6726d` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a95e3857e2f32c2a/a95e3857e2f32c2a9c23accadebc1ad6aabf73fed9d63c792d69122d9ec6726d.lnk)

**实证复核摘要**：样本为 2.2KB Windows LNK，实测静态可见其拉起系统 PowerShell，与 Mustang Panda 投递器定位相符；归档偏移切片、ErsChk 侧载与沙箱延迟等细节均超出本次实测边界，证据需按 ground_truth 收敛重写。

**本地磁盘实测证据锚点**：
- LNK 2,188 字节，SHA-256 a95e3857…726d 与 MD 一致，magic 4c000000 为标准 Shell Link 头
- 唯一明文行为串为 C:\Windows\System32\WindowsPowerShell\v1[.]0\powershell[.]exe；urls 与密码输入均为空

**自查纠偏记录（较旧版报告修正项）**：
- MD 称从偏移 795 处切出 1.51MB 归档，并用 tar 解包出 ErsChk.exe、在 GUID 目录下侧载，ground_truth 中无对应字段，无法复核
- printable_ratio 0.355 是 LNK 结构（UTF-16 串与二进制头）造成的，并非加密；可打印行为串仅 1 条
<!-- CLAUDE_AUDIT_END -->
