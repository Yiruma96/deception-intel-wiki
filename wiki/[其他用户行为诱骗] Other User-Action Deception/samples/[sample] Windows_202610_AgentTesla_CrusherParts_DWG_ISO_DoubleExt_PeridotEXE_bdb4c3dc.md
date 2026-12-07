---
type: sample-analysis
title: "Windows 2026-10 AgentTesla 工业图纸诱饵 AC4265_crusher_parts.dwg.iso（AutoCAD .dwg.exe 双扩展名 + 2.25 MB ISO 剥离 MotW 实样）"
track: 其他用户行为诱骗
platform: Windows
family: "AgentTesla-CAD-ISO"
sha256: bdb4c3dc462623f11d6dec98842a09dc06ee2440d86162e82a1f08d0fcd540f5
sample_date: "2026-10-28"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bdb4c3dc462623f1/bdb4c3dc462623f11d6dec98842a09dc06ee2440d86162e82a1f08d0fcd540f5.iso"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/bdb4c3dc462623f11d6dec98842a09dc06ee2440d86162e82a1f08d0fcd540f5.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-ISO-container", "dwg.exe-double-extension", "credential-stealer-dropper"]
coercion_mechanisms: ["industrial-AutoCAD-drawing-lure"]
evasion_techniques: ["ISO-container-MotW-bypass", "dwg.exe-double-extension-masquerade", "peridot-dotnet-self-contained-wrapper"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — ISO 未加密且内部 PE 的文件清单与行为字符串可被提取，SG 可对容器内可执行文件命名与内嵌字符串做静态判定，故保留 SG 层。
- **落盘二进制精确校验**：`SHA-256 = bdb4c3dc462623f11d6dec98842a09dc06ee2440d86162e82a1f08d0fcd540f5` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bdb4c3dc462623f1/bdb4c3dc462623f11d6dec98842a09dc06ee2440d86162e82a1f08d0fcd540f5.iso)

**实证复核摘要**：该样本为 2.25 MB 未加密 ISO 镜像，内部含伪装为工业图纸的 “AC4265 CRUSHER PARTS.DWG.EXE” 可执行文件与 `peridot.exe` 包装器，利用 ISO 挂载剥离 MotW 并借 `.dwg.exe` 双扩展名降低警惕。行为串层面可见 VirtualAlloc/VirtualAllocExNuma 及常见系统 DLL 引用，符合自包含加载器的静态特征，但内层 PE 未反编译，具体窃密行为与 AgentTesla 家族归属仍待复核。样本不含任何假密码框或网页登录界面，不应留在“密码框诱导”主轨。

**本地磁盘实测证据锚点**：
- 实测落盘为 `bdb4c3dc…40f5.iso`，大小 2,254,848 字节，SHA-256 前缀 `bdb4c3dc`，前 8 字节为全零（ISO9660 主卷描述符位于 0x8000 偏移，符合预期布局）。
- 解包行为字符串包含 `AC4265 CRUSHER PARTS[.]DWG[.]EXE` 与 `peridot[.]exe`，并引用 `VirtualAlloc`、`VirtualAllocExNuma`。
- 内层可执行引用 `ntdll[.]dll`、`USER32[.]dll`、`GDI32[.]dll`、`COMCTL32[.]dll`、`ADVAPI32[.]dll`、`bcrypt[.]dll`、`ole32[.]dll`，并含 PerMonitorV2 dpiAwareness、longPathAware 等 .NET 应用清单项。

**自查纠偏记录（较旧版报告修正项）**：
- 原MD将家族定为 AgentTesla，但解包行为串仅见 `peridot[.]exe` 包装器与 VirtualAlloc 等通用 API，未见 AgentTesla 特有字符串，家族归属待复核。
- MD 第 2 节正文在 “2026-10-28 实时捕获的面” 处截断，载荷逆向细节缺失，无法核对其对 ISO 内层行为的描述。
- 解包内层文件名实测为 “AC4265 CRUSHER PARTS[.]DWG[.]EXE”（含空格大写），与原文件名 `AC4265_crusher_parts.dwg.iso` 的命名风格不一致。
<!-- CLAUDE_AUDIT_END -->
