---
title: "巴基斯坦 APT36（Transparent Tribe）2026-02 CrimsonRAT 极简快捷方式 LNK（start /MIN ~\mycsd.bat + shell32 图标实样）"
type: sample_analysis
track: APT攻击
platform: Windows
family: "APT36 (Transparent Tribe / CrimsonRAT)"
sha256: 94719581be164d57ce482f3759dbc40d772a6b469687b88036e3075cca784ea5
first_seen: "2026-02-13"
source_pool: live_malwarebazaar
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Transparent Tribe APT36监控招标邮件ISO镜像诱双击LNK落ObliqueRAT.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\94719581be164d57\\94719581be164d57ce482f3759dbc40d772a6b469687b88036e3075cca784ea5.lnk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\94719581be164d57ce482f3759dbc40d772a6b469687b88036e3075cca784ea5.zip"
attack_surface: ["windows_lnk_shortcut", "cmd_execution_chain"]
coercion_mechanisms: ["lnk_double_click_lure"]
evasion_techniques: ["no_plaintext_ioc", "minimal_lnk_payload"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Transparent Tribe APT36监控招标邮件ISO镜像诱双击LNK落ObliqueRAT.md"
deception_subtype: apt_spearphish_chain
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — LNK 可打印率 0.219 且明文字符串极少，无诱饵文本或链接判定面，SG 不应盲标。
- **落盘二进制精确校验**：`SHA-256 = 94719581be164d57ce482f3759dbc40d772a6b469687b88036e3075cca784ea5` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/94719581be164d57/94719581be164d57ce482f3759dbc40d772a6b469687b88036e3075cca784ea5.lnk)

**实证复核摘要**：样本确为 2,535 字节 Windows LNK 且哈希一致，可确认其以 cmd.exe 系统命令行作为拉起端；但 MD 所述 ~\mycsd.bat 与 start /MIN 参数未在字节中复现，证据需按实测重写，静态边界为不透明二进制。

**本地磁盘实测证据锚点**：
- LNK 魔数与短文件名格式一致，样本 2,535 字节；interesting_strings 仅见 cmd.exe 与 C:\Windows\System32\cmd.exe。
- urls 为空且无 mycsd.bat/start 明文，仅能确认快捷方式指向系统命令行拉起。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称 start /MIN ~\mycsd.bat 隐藏批处理，但 ground_truth 明文仅有 cmd.exe，未出现 mycsd.bat 或 start 参数
- MD 的 solvable_layers 含 SG，与不透明 LNK 边界不符
<!-- CLAUDE_AUDIT_END -->
