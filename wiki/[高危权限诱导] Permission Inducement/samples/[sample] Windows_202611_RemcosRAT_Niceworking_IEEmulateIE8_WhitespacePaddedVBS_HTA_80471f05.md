---
type: sample-analysis
title: "Windows 2026-11 RemcosRAT 兼容模式 HTA 载荷 niceworking.hta（IE=EmulateIE8 强降级渲染 + 250 空格拉伸超长 VBScript 变量混淆实样）"
track: "高危权限诱导"
platform: "Windows"
family: "RemcosRAT-EmulateIE8-HTA"
sha256: "80471f058c53e11aa44ebdcd1dfe9c91d946bac64cac2091d7b81bb6e1332ed1"
sample_date: "2026-11-26"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/80471f058c53e11a/80471f058c53e11aa44ebdcd1dfe9c91d946bac64cac2091d7b81bb6e1332ed1.hta"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/80471f058c53e11aa44ebdcd1dfe9c91d946bac64cac2091d7b81bb6e1332ed1.zip"
parent_page: "[事件] Remcos RAT 假发票tar.lz与DBatLoader绕过UAC关闭Defender远控案.md"
attack_surface: ["Windows-HTA-MSHTA-Execution", "Windows-RAT-Delivery"]
coercion_mechanisms: ["web-or-attachment-hta-direct-launch"]
evasion_techniques: ["ie-emulateie8-vbscript-engine-downgrade", "250-space-whitespace-padding-variable-bloat", "mixed-case-script-tag-evasion"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-11 RemcosRAT 兼容模式 HTA 载荷 niceworking.hta（IE=EmulateIE8 强降级渲染 + 250 空格拉伸超长 VBScript 变量混淆实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`RemcosRAT-EmulateIE8-HTA` | 关联事件页：[[[事件] Remcos RAT 假发票tar.lz与DBatLoader绕过UAC关闭Defender远控案]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `80471f058c53e11aa44ebdcd1dfe9c91d946bac64cac2091d7b81bb6e1332ed1` |
| **归档 SHA-256（MalwareBazaar）** | `80471f058c53e11aa44ebdcd1dfe9c91d946bac64cac2091d7b81bb6e1332ed1` |
| **原始样本名 / 格式 / 体积** | `niceworking.hta` / `hta` / `16,805` bytes |
| **捕获时间 / 家族标签** | `2026-11-26` / `RemcosRAT` |
| **本地解压样本路径（永久留存）** | [80471f058c53e11aa44ebdcd1dfe9c91d946bac64cac2091d7b81bb6e1332ed1.hta](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/80471f058c53e11a/80471f058c53e11aa44ebdcd1dfe9c91d946bac64cac2091d7b81bb6e1332ed1.hta) |
| **本地原始加密归档（永久留存）** | [80471f058c53e11aa44ebdcd1dfe9c91d946bac64cac2091d7b81bb6e1332ed1.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/80471f058c53e11aa44ebdcd1dfe9c91d946bac64cac2091d7b81bb6e1332ed1.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-11-26 实时捕获的 **`RemcosRAT` 武器化 HTA 加载器 `niceworking.hta`**（16.8 KB）。样本利用 `<meta http-equiv="X-UA-Compatible" content="IE=EmulateIE8">` 强制 `mshta.exe` 启用旧版 IE8 文档模式以保证 VBScript 引擎无条件解析执行，同时使用大小写混写标签 `<SCript LAnguage="vBSCRIpT">`，并在 `Dim` 与每个 120 字符随机变量名之间灌入超过 **250 个连续空白字符** 以破坏行级正则匹配与静态关键词窗口扫描，随后解码落地 `RemcosRAT` 远控体。

### 实测字节级取证证据
- IE8 降级与超长空白拉伸铁证：`<meta http-equiv='X-UA-Compatible' content='IE=EmulateIE8'>` + `<SCript LAnguage='vBSCRIpT'>` + `Dim <250+空格> fOeguVZODlQqjTFSZux...`（16,805 字节）。

## 3. 端到端诱骗与执行链条

经由邮件链接或 ClickFix 调用 `mshta.exe` 打开 `niceworking.hta` -> 强制 IE8 模式激活 VBScript 引擎 -> 解码释放并启动 `RemcosRAT` 远程接管主机。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 `.hta` 规范化空白字符与大小写后识别 `IE=EmulateIE8` + 畸长随机 VBScript 变量名静态判黑；`HSDR` 阻断 `mshta.exe` 派生 `powershell`/`cmd` 或释放可执行体。
