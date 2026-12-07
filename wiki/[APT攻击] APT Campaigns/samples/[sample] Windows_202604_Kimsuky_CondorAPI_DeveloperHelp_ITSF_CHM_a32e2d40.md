---
type: sample-analysis
title: "Windows 2026-04 朝鲜 Kimsuky 面向开发者的伪造 API 帮助文档 Condor_API-1.chm（16.3 KB ITSF 编绎帮助载体，与同期 api_reference.chm 形成研发鱼叉系列实样）"
track: "APT攻击"
platform: "Windows"
family: "Kimsuky-DevAPI-CHM"
sha256: "a32e2d400bb7feb63d29738d6a31959228530974fe928b9c48787fadaf17d8a0"
sample_date: "2026-04-15"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a32e2d400bb7feb6/a32e2d400bb7feb63d29738d6a31959228530974fe928b9c48787fadaf17d8a0.chm"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/a32e2d400bb7feb63d29738d6a31959228530974fe928b9c48787fadaf17d8a0.zip"
parent_page: "[APT] Kimsuky假冒Daily NK韩文媒体邮件诱开CHM触发Shortcut窃密.md"
attack_surface: ["Windows-CHM-CompiledHelp-Execution", "APT-Developer-SupplyChain-Spearphishing"]
coercion_mechanisms: ["software-sdk-api-reference-documentation-lure"]
evasion_techniques: ["itsf-chm-lzx-compressed-payload-hiding", "hh-exe-shortcut-activex-execution"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-04 朝鲜 Kimsuky 面向开发者的伪造 API 帮助文档 Condor_API-1.chm（16.3 KB ITSF 编绎帮助载体，与同期 api_reference.chm 形成研发鱼叉系列实样）

> 归属主线：`APT攻击` | 平台：`Windows` | 家族：`Kimsuky-DevAPI-CHM` | 关联事件页：[[[APT] Kimsuky假冒Daily NK韩文媒体邮件诱开CHM触发Shortcut窃密]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `a32e2d400bb7feb63d29738d6a31959228530974fe928b9c48787fadaf17d8a0` |
| **归档 SHA-256（MalwareBazaar）** | `a32e2d400bb7feb63d29738d6a31959228530974fe928b9c48787fadaf17d8a0` |
| **原始样本名 / 格式 / 体积** | `Condor_API-1.chm` / `chm` / `16,311` bytes |
| **捕获时间 / 家族标签** | `2026-04-15` / `Kimsuky` |
| **本地解压样本路径（永久留存）** | [a32e2d400bb7feb63d29738d6a31959228530974fe928b9c48787fadaf17d8a0.chm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a32e2d400bb7feb6/a32e2d400bb7feb63d29738d6a31959228530974fe928b9c48787fadaf17d8a0.chm) |
| **本地原始加密归档（永久留存）** | [a32e2d400bb7feb63d29738d6a31959228530974fe928b9c48787fadaf17d8a0.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a32e2d400bb7feb63d29738d6a31959228530974fe928b9c48787fadaf17d8a0.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-04-15 实时捕获的 **朝鲜国家级组织 `Kimsuky`（Emerald Sleet / Velvet Chollima）面向软件研发与加密工程师的武器化帮助文档 `Condor_API-1.chm`**（16,311 字节标准 `ITSF` LZX 压缩帮助文档，仅 5 天前同团伙亦投放同类主题 `api_reference.chm` `1eff237d`）。不同于传统面向外交记者的媒体约稿话术，2026 年春季 `Kimsuky` 将其标志性的 `.chm`（`hh.exe` + 隐藏 `Shortcut` ActiveX 对象自动触发点击命令）扩展至“SDK/API 接口文档”研发场景，利用 `.chm` 内部 LZX 压缩隐藏 `/page_1.html` 中的恶意脚本，在工程师双击查阅接口文档瞬间静默派生命令窃取源码、SSH 密钥与云凭据。

### 实测字节级取证证据
- ITSF 帮助文档与开发者 API 主题铁证：文件头 `ITSF`（16,311 字节），内部索引检出 `/page_1.html`、`/ $OBJINST`、`/$WWAssociativeLinks/` 等编译帮助核心流，配合 5 日前孪生研发诱饵 `api_reference.chm`（13,254 字节）。

## 3. 端到端诱骗与执行链条

冒充技术合作方或接口联调需求向研发人员投递 `Condor_API-1.chm` -> 双击由 `hh.exe` 渲染 `/page_1.html` -> 触发隐藏 `Shortcut` 对象静默拉起命令脚本植入 `Kimsuky` 侦察后门。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对邮件/即时通讯下载的 `.chm` 强制解压 LZX 流检查 `CLSID:adb880a6-d8ff-11cf-9377-00aa003b7a11`（Shortcut 控件）与 `Click()` 自动触发；`HSDR` 零容忍阻断 `hh.exe` 派生 `cmd`/`powershell`/`wscript` 子进程。
