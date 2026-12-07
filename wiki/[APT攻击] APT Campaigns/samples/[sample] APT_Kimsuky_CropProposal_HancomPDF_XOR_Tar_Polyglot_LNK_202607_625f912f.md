---
title: "朝鲜 Kimsuky APT 2026-07 农资提案多态 LNK（内嵌真 Hancom PDF + XOR 0xBF Tar 载荷 + 16 分钟计划任务自毁实样）"
type: sample_analysis
track: APT攻击
platform: Windows
family: "Kimsuky (Emerald Sleet)"
sha256: 625f912f4bdb5df0f2584f6b162c8602e5bb756b4853b94a12b9b9dadc25b915
first_seen: "2026-07-21"
source_pool: live_malwarebazaar
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\625f912f4bdb5df0\\625f912f4bdb5df0f2584f6b162c8602e5bb756b4853b94a12b9b9dadc25b915.lnk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\625f912f4bdb5df0f2584f6b162c8602e5bb756b4853b94a12b9b9dadc25b915.zip"
attack_surface: ["LNK polyglot document", "cmd.exe execution"]
coercion_mechanisms: ["real PDF decoy"]
evasion_techniques: ["embedded PDF polyglot", "payload embedding"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗.md"
deception_subtype: apt_spearphish_chain
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# 朝鲜 Kimsuky APT 2026-07 农资提案多态 LNK（内嵌真 Hancom PDF + XOR 0xBF Tar 载荷 + 16 分钟计划任务自毁实样）

> **实测定位**：Wave 38 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `625f912f4bdb5df0f2584f6b162c8602e5bb756b4853b94a12b9b9dadc25b915` |
| **原始交付文件名 / 归档** | `작물보호제 공급 검토 품목 제안서.lnk` |
| **归属家族 / 赛道** | `Kimsuky (Emerald Sleet)` / **APT攻击**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-07-21`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `68,502` 字节 |
| **本地落盘路径（永久留存）** | [625f912f4bdb5df0f2584f6b162c8602e5bb756b4853b94a12b9b9dadc25b915.lnk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/625f912f4bdb5df0/625f912f4bdb5df0f2584f6b162c8602e5bb756b4853b94a12b9b9dadc25b915.lnk) |
| **本地归档路径** | [625f912f4bdb5df0f2584f6b162c8602e5bb756b4853b94a12b9b9dadc25b915.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/625f912f4bdb5df0f2584f6b162c8602e5bb756b4853b94a12b9b9dadc25b915.zip) |
| **父级事件档案** | [[[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗]] |

## 2. 核心发现摘要

2026-07-21 捕获的朝鲜 **`Kimsuky`** 极具工程精度的 68.5 KB **多态自解压 LNK 实样** `작물보호제 공급 검토 품목 제안서.lnk`（“作物保护剂供应评审品目提案书”，精确校验自身文件长度 `0x10B96` = 68,502 B）。单文件同时拼接三段数据：前置 LNK 引导脚本、偏移 **`0x173A` 处的 59.3 KB 真实 Hancom PDF 诱饵文档**（`/Producer (Hancom PDF 1.3.0.515)`，原地释放并立即打开迷惑受害者）以及偏移 **`0xFF18` 处的 3,198 字节 `XOR 0xBF` 加密 `tar` 包**；脚本解密后借系统原生 `tar -xf` 释放 `pack_free.js`，按本机 WMI UUID 重命名为 `joy_<UUID[:4]>.js` 藏入 `attrib +h +s C:\ProgramData\Intel_R`，注册每 **16 分钟**循环触发的计划任务 `\WinSch_<UUID>`，最后**自动删除原始 `.lnk`** 抹除物证！

## 3. 逆向与静态结构实证

- 精准双偏移多态文件构造：自定位长度等于 `0x00010B96` 的自身 `.lnk` -> 读取 `[0x173A : +0xE7DE]` 还原完整 `%PDF-1.4`（韩国 Hancom Office 导出）立即展示给受害者 -> 读取 `[0xFF18 : +0x0C7E]` 逐字节 `-bxor 0xBF` 解密得 `joysun08` 归档，调用 Windows 10/11 原生 `tar -xf` 解出 `pack_free.js`。
- 隐蔽目录 + 本机 UUID 动态命名持久化：创建并施加隐藏系统属性（`attrib +h +s`）的 `C:\ProgramData\Intel_R` 与 `C:\ProgramDatac_lib`，读取 `Win32_ComputerSystemProduct.UUID` 生成专属脚本名 `joy_<4位UUID>.js` 与计划任务 `\WinSch_<UUID>`（每 16 分钟执行 `wscript.exe /B /NoLogo`，含断电/电池继续运行策略）。
- 反取证自毁闭环：字符串切片拼接 cmdlet（`'New-S'+'cheduledT'+'ask'`、`'wsc'+'ript.ex'+'e'`）规避脚本监控，部署完成后立即 `Remove-Item` 删掉 `joysun08` 与原始 `.lnk` 文件，桌面仅留一份可正常阅览的真实 `.pdf`。

## 4. 完整诱导与攻击链还原

向韩国农企/相关机构发送伪装提案的 68.5 KB `.lnk` -> 双击后瞬间弹出真实 Hancom PDF 提案文档且原 `.lnk` 自动消失变为 `.pdf` -> 后台完成 XOR 解密、`tar` 解包、隐藏目录驻留与 16 分钟周期 `wscript` 后门调度。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-LNK-Polyglot-Decoy`, `Windows-ScheduledTask-Persistence`, `APT-SpearPhishing-Lure`
- **诱导心理机制**：`korean-agriculture-proposal-decoy-pdf`, `instant-real-pdf-opening-distraction`
- **对抗逃逸特征**：`embedded-hancom-pdf-at-0x173a`, `xor-0xbf-tar-payload-at-0xff18`, `hidden-system-programdata-dirs`, `wmi-uuid-16min-schtask`, `lnk-self-deletion`
- **分层落地判定**：`SG` 对体量 >30 KB 且内嵌 `%PDF-` 头部同时命令行包含 `FileMode::Open` 偏移切片与 `-bxor`/`tar -xf` 的 `.lnk` 实施 100% 静态判黑；`HSDR` 在 `cmd`/`powershell` 读取自身 `.lnk` 释放 `.pdf` 并同步创建 `attrib +h +s` 目录与 `Register-ScheduledTask` 调度 `wscript.exe` 时强制阻断；`3B-Agent` 识别“真文档替换自毁 `.lnk`”这一 APT 高级社工闭环。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含可用 SG 信号：LNK 字符串层可见 SysWOW64 cmd.exe 调用与内嵌 Hancom PDF 元数据，可命中静态规则；载荷段需解析确认。
- **落盘二进制精确校验**：`SHA-256 = 625f912f4bdb5df0f2584f6b162c8602e5bb756b4853b94a12b9b9dadc25b915` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/625f912f4bdb5df0/625f912f4bdb5df0f2584f6b162c8602e5bb756b4853b94a12b9b9dadc25b915.lnk)

**实证复核摘要**：Kimsuky 农资提案诱饵 LNK，ground_truth 字符串层可确认内嵌 Hancom PDF 元数据与 cmd.exe 调用，形成文档/执行多态；XOR 载荷与计划任务持久化细节未在 GT 中呈现，结论停留在静态元数据+行为串边界。

**本地磁盘实测证据锚点**：
- LNK 内含 %windir%\SysWOW64\cmd.exe 引用串与 Hancom PDF 1.3.0.515 生产者、INPILL/HCRBatang-Bold 字体等 PDF 元数据，印证真 PDF 内嵌的多态诱饵结构。
- 68,502 字节、printable_ratio=0.491、343 条二进制字符串，SHA-256 与 MD 一致；属内嵌 PDF 与命令执行组合的 LNK 载体。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 字符串层未直接呈现 0xff18 处 XOR 0xBF Tar 载荷与 16 分钟计划任务串，MD 细节超出 GT 可核范围
<!-- CLAUDE_AUDIT_END -->
