---
type: sample-analysis
title: "Windows 2026-10 AgentTesla 工业图纸诱饵 AC4265_crusher_parts.dwg.iso（AutoCAD .dwg.exe 双扩展名 + 2.25 MB ISO 剥离 MotW 实样）"
track: "密码框诱导"
platform: "Windows"
family: "AgentTesla-CAD-ISO"
sha256: "bdb4c3dc462623f11d6dec98842a09dc06ee2440d86162e82a1f08d0fcd540f5"
sample_date: "2026-10-28"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bdb4c3dc462623f1/bdb4c3dc462623f11d6dec98842a09dc06ee2440d86162e82a1f08d0fcd540f5.iso"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/bdb4c3dc462623f11d6dec98842a09dc06ee2440d86162e82a1f08d0fcd540f5.zip"
parent_page: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
attack_surface: ["Windows-ISO-DiskMount-MotWBypass", "Windows-Credential-Stealer"]
coercion_mechanisms: ["industrial-autocad-dwg-blueprint-double-extension-lure"]
evasion_techniques: ["iso-container-motw-bypass", "dwg-exe-double-extension-masquerade", "dotnet-self-contained-peridot-wrapper"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-10 AgentTesla 工业图纸诱饵 AC4265_crusher_parts.dwg.iso（AutoCAD .dwg.exe 双扩展名 + 2.25 MB ISO 剥离 MotW 实样）

> 归属主线：`密码框诱导` | 平台：`Windows` | 家族：`AgentTesla-CAD-ISO` | 关联事件页：[[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `bdb4c3dc462623f11d6dec98842a09dc06ee2440d86162e82a1f08d0fcd540f5` |
| **归档 SHA-256（MalwareBazaar）** | `bdb4c3dc462623f11d6dec98842a09dc06ee2440d86162e82a1f08d0fcd540f5` |
| **原始样本名 / 格式 / 体积** | `AC4265_crusher_parts.dwg.iso` / `iso` / `2,254,848` bytes |
| **捕获时间 / 家族标签** | `2026-10-28` / `AgentTesla` |
| **本地解压样本路径（永久留存）** | [bdb4c3dc462623f11d6dec98842a09dc06ee2440d86162e82a1f08d0fcd540f5.iso](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/bdb4c3dc462623f1/bdb4c3dc462623f11d6dec98842a09dc06ee2440d86162e82a1f08d0fcd540f5.iso) |
| **本地原始加密归档（永久留存）** | [bdb4c3dc462623f11d6dec98842a09dc06ee2440d86162e82a1f08d0fcd540f5.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/bdb4c3dc462623f11d6dec98842a09dc06ee2440d86162e82a1f08d0fcd540f5.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-10-28 实时捕获的面向制造业/重工采购工程师的 **`AgentTesla` 工业 CAD 图纸诱饵 `AC4265_crusher_parts.dwg.iso`**（2.25 MB）。攻击者精准切入机械制造询价场景，将内部恶意程序命名为双扩展名 **`AC4265 CRUSHER PARTS.DWG.EXE`**（内含现代 .NET `SocketsHttpHandler` / `JsonSerializer` 与 `peridot.exe` 元数据），封装在 `.iso` 光盘映像中绕过邮件网关与 Windows Mark-of-the-Web（MotW）限制；由于 Windows 资源管理器默认隐藏已知文件扩展名，工程师挂载后仅见 `AC4265 CRUSHER PARTS.DWG`，误双击即触发 `AgentTesla` 全量收割浏览器、Outlook、VPN 与 FTP 凭据。

### 实测字节级取证证据
- ISO 内双扩展名 CAD 执行体铁证：光盘目录提取 `AC4265 CRUSHER PARTS[.]DWG[.]EXE` 与 `peridot[.]exe`、`System.Net.SocketsHttpHandler.Http3Support`（2,254,848 字节）。

## 3. 端到端诱骗与执行链条

向制造企业采购/技术部发送破碎机零件 CAD 图纸 `AC4265_crusher_parts.dwg.iso` -> 双击自动挂载虚拟光驱 -> 误点击隐藏 `.EXE` 后缀的 `.DWG.EXE` -> `AgentTesla` 窃取企业邮箱、浏览器与剪贴板凭据。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 `.iso` 内部含 `<文档/图纸后缀>.exe` 双扩展名直接 100% 静态判黑；`HSDR` 对新挂载虚拟光驱内启动的未签名可执行体访问浏览器 Login Data/邮箱凭据库即时拦截。
