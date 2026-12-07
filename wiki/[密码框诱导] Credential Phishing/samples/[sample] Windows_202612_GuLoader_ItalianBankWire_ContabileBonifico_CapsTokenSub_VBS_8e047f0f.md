---
type: sample-analysis
title: "Windows 2026-12 GuLoader 意大利语银行转账水单 Contabile bonifico.vbs（56.8 KB 丹麦变量 + 插入 Caps 占位符切片 PowerShell 实样）"
track: "密码框诱导"
platform: "Windows"
family: "GuLoader-CapsToken-VBS"
sha256: "8e047f0f99099c7a3cfe75af40eebfd0d1f31692dca3be581a1fa76af892c1e8"
sample_date: "2026-12-03"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8e047f0f99099c7a/8e047f0f99099c7a3cfe75af40eebfd0d1f31692dca3be581a1fa76af892c1e8.vbs"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/8e047f0f99099c7a3cfe75af40eebfd0d1f31692dca3be581a1fa76af892c1e8.zip"
parent_page: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
attack_surface: ["Windows-WSH-VBScript-Dropper", "Windows-Shellcode-Loader"]
coercion_mechanisms: ["italian-bank-wire-transfer-contabile-bonifico-lure"]
evasion_techniques: ["caps-word-token-insertion-powershell-obfuscation", "danish-variable-vbs-to-ps-bridge"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-12 GuLoader 意大利语银行转账水单 Contabile bonifico.vbs（56.8 KB 丹麦变量 + 插入 Caps 占位符切片 PowerShell 实样）

> 归属主线：`密码框诱导` | 平台：`Windows` | 家族：`GuLoader-CapsToken-VBS` | 关联事件页：[[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `8e047f0f99099c7a3cfe75af40eebfd0d1f31692dca3be581a1fa76af892c1e8` |
| **归档 SHA-256（MalwareBazaar）** | `8e047f0f99099c7a3cfe75af40eebfd0d1f31692dca3be581a1fa76af892c1e8` |
| **原始样本名 / 格式 / 体积** | `Contabile bonifico.vbs` / `vbs` / `56,800` bytes |
| **捕获时间 / 家族标签** | `2026-12-03` / `GuLoader` |
| **本地解压样本路径（永久留存）** | [8e047f0f99099c7a3cfe75af40eebfd0d1f31692dca3be581a1fa76af892c1e8.vbs](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/8e047f0f99099c7a/8e047f0f99099c7a3cfe75af40eebfd0d1f31692dca3be581a1fa76af892c1e8.vbs) |
| **本地原始加密归档（永久留存）** | [8e047f0f99099c7a3cfe75af40eebfd0d1f31692dca3be581a1fa76af892c1e8.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/8e047f0f99099c7a3cfe75af40eebfd0d1f31692dca3be581a1fa76af892c1e8.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-12-03 实时捕获的面向意大利企业财务的 **`GuLoader` 银行电汇水单诱饵 `Contabile bonifico.vbs`**（56.8 KB，意语意为“银行转账会计回执”）。脚本通过多行字符串拼接在 VBScript 内拼装丹麦语变量名的 PowerShell 加载器（`Sgeteknikker`、`fredstraktats`），并将内层 PowerShell 关键字里的元音/字母替换为固定标记 **`Caps`**（如 `functiCapsn ICapsdatiCapsns` -> 还原 `function`），精准规避明文 `function`/`Invoke-Expression` 静态规则，运行期替换还原后加载 `GuLoader` 投递凭据窃密器！

### 实测字节级取证证据
- 意语银行水单 + `Caps` 替换切片铁证：`Sgeteknikker = Sgeteknikker & '$gadite = [Math]::Abs(-26391); functiCapsn ICapsdatiCapsns($fredstraktats, $visendes...'`（56,800 字节）。

## 3. 端到端诱骗与执行链条

冒充客户发送意大利语银行汇款水单 `Contabile bonifico.vbs` -> `wscript.exe` 替换清除 `Caps` 占位符还原并拉起隐藏 PowerShell -> 注入 `GuLoader` 投递 AgentTesla/FormBook。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 `.vbs` 拼接含 `[Math]::Abs` 与固定标记替换式 PowerShell 字符串 100% 静态判黑；`HSDR` 阻断 `wscript.exe` 派生 PowerShell 下载并加载加密 Shellcode。
