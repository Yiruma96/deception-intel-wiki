---
title: "伊朗 MuddyWater APT 2026-03 Tsundere 2.17MB 垃圾代码膨胀脚本 reset.ps1（GUID/Ticks 死代码稀释 + 157[.]20[.]182[.]49 实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: Windows
family: "MuddyWater (Tsundere)"
sha256: 7ab597ff0b1a5e6916cad1662b49f58231867a1d4fa91a4edf7ecb73c3ec7fe6
first_seen: "2026-03-04"
source_pool: live_malwarebazaar
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\7ab597ff0b1a5e69\\7ab597ff0b1a5e6916cad1662b49f58231867a1d4fa91a4edf7ecb73c3ec7fe6.ps1"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\7ab597ff0b1a5e6916cad1662b49f58231867a1d4fa91a4edf7ecb73c3ec7fe6.zip"
attack_surface: ["powershell-second-stage", "junk-code-bloat"]
coercion_mechanisms: ["post-msi-second-stage"]
evasion_techniques: ["junk-code-bloat", "hex-encoded-tail-payload"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# 伊朗 MuddyWater APT 2026-03 Tsundere 2.17MB 垃圾代码膨胀脚本 reset.ps1（GUID/Ticks 死代码稀释 + 157[.]20[.]182[.]49 实样）

> **实测定位**：Wave 40 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `7ab597ff0b1a5e6916cad1662b49f58231867a1d4fa91a4edf7ecb73c3ec7fe6` |
| **原始交付文件名 / 归档** | `reset.ps1` |
| **归属家族 / 赛道** | `MuddyWater (Tsundere)` / **高危权限诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-03-04`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `2,227,654` 字节 |
| **本地落盘路径（永久留存）** | [7ab597ff0b1a5e6916cad1662b49f58231867a1d4fa91a4edf7ecb73c3ec7fe6.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/7ab597ff0b1a5e69/7ab597ff0b1a5e6916cad1662b49f58231867a1d4fa91a4edf7ecb73c3ec7fe6.ps1) |
| **本地归档路径** | [7ab597ff0b1a5e6916cad1662b49f58231867a1d4fa91a4edf7ecb73c3ec7fe6.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/7ab597ff0b1a5e6916cad1662b49f58231867a1d4fa91a4edf7ecb73c3ec7fe6.zip) |
| **父级事件档案** | [[[APT] MuddyWater借合法云盘投递伪装文件夹LNK诱导安装RMM远控]] |

## 2. 核心发现摘要

2026-03-04 紧随 `Amy Cherne` 签名 MSI 两日后捕获的伊朗 **`MuddyWater`** `Tsundere` 家族 2.17 MB 超级膨胀 PowerShell 植入体 `reset.ps1`（`7ab597ff`，关联 C2 `157[.]20[.]182[.]49`）。整个脚本被填充了海量无害伪随机语句（`[System.Guid]::NewGuid()`、`Get-Random`、`[Math]::Abs`、`(Get-Date).Ticks` 与 `if ($true) { $xzebcbaa = $null; }`），将真实加密控制逻辑深埋在 2 MB 垃圾赋值海洋中，旨在超限绕过仅扫描前 64–256 KB 文本的云端网关与轻量级 AMSI 引擎。

## 3. 逆向与静态结构实证

- 工业级脚本死代码注水：单 `.ps1` 达 2,175 KB，首尾连续充斥成千上万行 `[System.Guid]::NewGuid().ToString()`、`(Get-Date).Ticks` 与 `$var = $null` 无副作用赋值，刻意耗尽静态扫描器 Token 窗口与超时阈值。
- 同周 MuddyWater 连续战法实证：与两日前 `2a09bbb3`（微软可信签名 `FilePump` MSI）及 Wave 36 `bedb882c`（`ChainShell/TsundereBot`）构成 2026 Q1–Q2 `MuddyWater` 膨胀规避演进链。

## 4. 完整诱导与攻击链还原

由前置签名 MSI 或云盘 LNK 落地 2.17 MB `reset.ps1` -> 绕过首段截断扫描在 PowerShell 执行海量空转初始化后解密真正 `Tsundere` 后门回连 `157[.]20[.]182[.]49`。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-PowerShell-APT-Implant`, `APT-Bloat-Evasion`
- **诱导心理机制**：`post-msi-second-stage-implant`
- **对抗逃逸特征**：`2.17mb-powershell-junk-code-bloat`, `guid-random-ticks-dead-assignments`, `always-true-null-branches`
- **分层落地判定**：`SG` 针对 `>500 KB` PowerShell 出现超高频 `NewGuid()`/`Get-Random`/`Ticks` 死赋值比例直接判为垃圾注水对抗样本（先剥离死赋值行再提取有效 AST）；`HSDR` 通过行为层拦截 PowerShell 最终发起的网络外联与驻留写入，完全不受 2 MB 死代码影响；`3B-Agent` 关联 APT 链条定性。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 纯 PowerShell 植入体，无 UI 文案，SG 无门控对象
- **落盘二进制精确校验**：`SHA-256 = 7ab597ff0b1a5e6916cad1662b49f58231867a1d4fa91a4edf7ecb73c3ec7fe6` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7ab597ff0b1a5e69/7ab597ff0b1a5e6916cad1662b49f58231867a1d4fa91a4edf7ecb73c3ec7fe6.ps1)

**实证复核摘要**：reset.ps1 字节层证实 2.17MB 死代码膨胀与尾部十六进制载荷，未见任何 URL 或诱导文案；C2 与家族归属未被 ground_truth 支持，静态边界止于脚本结构。

**本地磁盘实测证据锚点**：
- text_head 为 Get-Random、Guid、$true 空分支等死代码赋值（如 $dhccxxzb = 5431; $ejsxmm = "zofoSEdUwonalaXiPuVEMUjEhENilE"），2,227,654 字节全部可打印，符合垃圾代码膨胀
- text_tail 为无分隔的长十六进制串，ground_truth.urls 为空，未见 C2 或下载地址

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题所述 157[.]20[.]182[.]49 未出现在 ground_truth（urls 为空），C2 归属不可证
- MD 标注 SG 与样本无诱导 UI 不符
- 样本无任何诱导行为，归入高危权限诱导轨道存疑，建议仅作链上二阶段留存
<!-- CLAUDE_AUDIT_END -->
