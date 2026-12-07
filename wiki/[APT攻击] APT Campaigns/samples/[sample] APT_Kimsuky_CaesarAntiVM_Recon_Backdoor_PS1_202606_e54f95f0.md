---
title: "朝鲜 Kimsuky APT 2026-06 凯撒位移反虚拟机侦察脚本 5vyvx4z1.mhq.ps1（40KB 动态反沙箱与 ROT13 协议实样）"
type: sample_analysis
track: APT攻击
platform: Windows
family: "Kimsuky (Emerald Sleet)"
sha256: e54f95f0bc433c97026d8dcbabbf25181ac9199581f6f6365594243e2b182690
first_seen: "2026-06-19"
source_pool: live_malwarebazaar
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Kimsuky假冒Daily NK韩文媒体邮件诱开CHM触发Shortcut窃密.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\e54f95f0bc433c97\\e54f95f0bc433c97026d8dcbabbf25181ac9199581f6f6365594243e2b182690.ps1"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\e54f95f0bc433c97026d8dcbabbf25181ac9199581f6f6365594243e2b182690.zip"
attack_surface: ["PowerShell implant", "anti-VM reconnaissance"]
coercion_mechanisms: ["upstream spearphish lure"]
evasion_techniques: ["anti-VM blacklist", "user-agent spoofing"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Kimsuky假冒Daily NK韩文媒体邮件诱开CHM触发Shortcut窃密.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# 朝鲜 Kimsuky APT 2026-06 凯撒位移反虚拟机侦察脚本 5vyvx4z1.mhq.ps1（40KB 动态反沙箱与 ROT13 协议实样）

> **实测定位**：Wave 38 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `e54f95f0bc433c97026d8dcbabbf25181ac9199581f6f6365594243e2b182690` |
| **原始交付文件名 / 归档** | `5vyvx4z1.mhq.ps1` |
| **归属家族 / 赛道** | `Kimsuky (Emerald Sleet)` / **APT攻击**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-06-19`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `40,404` 字节 |
| **本地落盘路径（永久留存）** | [e54f95f0bc433c97026d8dcbabbf25181ac9199581f6f6365594243e2b182690.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/e54f95f0bc433c97/e54f95f0bc433c97026d8dcbabbf25181ac9199581f6f6365594243e2b182690.ps1) |
| **本地归档路径** | [e54f95f0bc433c97026d8dcbabbf25181ac9199581f6f6365594243e2b182690.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/e54f95f0bc433c97026d8dcbabbf25181ac9199581f6f6365594243e2b182690.zip) |
| **父级事件档案** | [[[APT] Kimsuky假冒Daily NK韩文媒体邮件诱开CHM触发Shortcut窃密]] |

## 2. 核心发现摘要

2026-06-19 捕获的朝鲜 **`Kimsuky`** 40.4 KB 二阶段 PowerShell 侦察与控制植入脚本 `5vyvx4z1.mhq.ps1`（`e54f95f0`，与前一日 `dfef3646` 共享同一多态生成框架）。脚本开头即构建函数 `vd` 通过混合内联凯撒移位（`+10`/`+13`）与 `-f`/`-join` 字符串切片检测 **VMware/VirtualBox 与逆向工具进程**（`vmxnet`、`vmsrvc`、`vmtoolsd`、`vmwaretray`、`vboxservice`、`vboxtray`、`idaq`、`idaq64`、`autoruns`、`dump...`），随后伪装 `Edge 141.0.0.0` UA 向 C2 `logs/<随机ID>` 端点上报初始标识（`ROT13('ORTVA') = 'BEGIN'`）并持续拉取远控指令。

## 3. 逆向与静态结构实证

- 多位移凯撒内联混淆：大量敏感词在运行期逐字符执行 `[char](97+(($c-97+10)%26))`（如 `+10` 移位检测进程、尾部 `+13` ROT13 解码 `'ORTVA'` -> `'BEGIN'`），叠加 `('{0}{1}{2}{3}' -f 'vm','sr','v','c')` 规避静态特征匹配。
- 完整分析环境黑名单：覆盖虚拟化驱动/服务与 IDA Pro/Sysinternals 逆向分析栈（`vmtoolsd`、`vboxservice`、`idaq`、`idaq64`、`autoruns`），确保在分析沙箱内静默退出不暴露 C2 交互。
- 多态生成器日更铁证：对比 6 月 18 日 `dfef3646`（移位 `+19/+22`，尾部 `FIKMR` -> `BEGIN`）与 6 月 19 日 `e54f95f0`（移位 `+10/+13`，尾部 `ORTVA` -> `BEGIN`），证实 Kimsuky 后台每日自动随机变更凯撒密钥与变量名。

## 4. 完整诱导与攻击链还原

由前置 `.lnk`/`.chm` 鱼叉载体落地并静默拉起 `5vyvx4z1.mhq.ps1` -> 率先运行 `vd` 探测虚拟化与逆向分析进程 -> 通过检测后伪装 Edge 141 浏览器回传主机信息至 `logs/` 端点并进入命令循环。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-PowerShell-APT-Implant`, `APT-AntiAnalysis-Recon`
- **诱导心理机制**：`post-lure-second-stage-implant`
- **对抗逃逸特征**：`caesar-shift-10-13-inline-decryption`, `vm-and-reverse-tool-process-blacklist`, `edge-141-useragent-spoofing`, `format-and-concat-string-splitting`
- **分层落地判定**：`SG` 针对 PowerShell 密集出现内联凯撒字符循环模板 `($c-ge65-and$c-le90)...%26` + 反沙箱进程切片组合直接标黑（彻底免疫每日密钥变更）；`HSDR` 通过 AMSI 解混淆后监控脚本采集系统敏感信息与非常规 HTTP 心跳；`3B-Agent` 关联 Kimsuky 二阶段驻留特征阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含明确 SG 信号：明文呈现反 VM/分析工具黑名单与伪装 UA 的 WebSession 外联代码。
- **落盘二进制精确校验**：`SHA-256 = e54f95f0bc433c97026d8dcbabbf25181ac9199581f6f6365594243e2b182690` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e54f95f0bc433c97/e54f95f0bc433c97026d8dcbabbf25181ac9199581f6f6365594243e2b182690.ps1)

**实证复核摘要**：40KB 级明文 PowerShell 植入体/侦察脚本，静态可确认反 VM 黑名单与 UA 伪装的外联逻辑；未执行样本，C2 端点未在 ground_truth 中解析，结论限于文本字节层。

**本地磁盘实测证据锚点**：
- 头部以明文与混淆串混排呈现 vmwaretray、vmxnet、vmsrvc、vmtoolsd、vboxservice、vboxtray、idaq64、autoruns、dumpcap 等 VM 与逆向工具黑名单，用于反沙箱侦察。
- 尾部伪造 Chrome/Edge 141 UA，经 WebSession 访问 logs/ 路径并以位移 13 还原 BEGIN 标记；40,404 字节全明文，SHA-256 与 MD 一致。
<!-- CLAUDE_AUDIT_END -->
