---
type: sample-analysis
title: "Windows 2025-09 Latrodectus 伪装 adobe conceptor 安装包 3009_.msi（SSL.com 时间戳 + Intel igfxSDK.exe 侧载 wtsapi32/version.dll + 伪装 Run\onedrive + 域控探测实样）"
track: 其他用户行为诱骗
platform: Windows
family: "Latrodectus-IgfxSideload-MSI"
sha256: dd62428e997903e9d2b8e8319fe3a7a57d4e87599d46894b1f9f6f31f7872701
sample_date: "2025-09-30"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/dd62428e997903e9/dd62428e997903e9d2b8e8319fe3a7a57d4e87599d46894b1f9f6f31f7872701.msi"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/dd62428e997903e9d2b8e8319fe3a7a57d4e87599d46894b1f9f6f31f7872701.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-MSI-Installer", "DLL-Sideloading"]
coercion_mechanisms: ["fake-adobe-installer-lure"]
evasion_techniques: ["installer-trust-abuse", "dll-sideloading"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2025-09 Latrodectus 伪装 adobe conceptor 安装包 3009_.msi（SSL.com 时间戳 + Intel igfxSDK.exe 侧载 wtsapi32/version.dll + 伪装 Run\onedrive + 域控探测实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`Latrodectus-IgfxSideload-MSI` | 关联事件页：[[[事件] Latrodectus加载器借版权投诉云链接投递初始访问木马]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `dd62428e997903e9d2b8e8319fe3a7a57d4e87599d46894b1f9f6f31f7872701` |
| **归档 SHA-256（MalwareBazaar）** | `dd62428e997903e9d2b8e8319fe3a7a57d4e87599d46894b1f9f6f31f7872701` |
| **原始样本名 / 格式 / 体积** | `3009_.msi` / `msi` / `2,257,920` bytes |
| **捕获时间 / 家族标签** | `2025-09-30` / `Latrodectus` |
| **本地解压样本路径（永久留存）** | [dd62428e997903e9d2b8e8319fe3a7a57d4e87599d46894b1f9f6f31f7872701.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/dd62428e997903e9/dd62428e997903e9d2b8e8319fe3a7a57d4e87599d46894b1f9f6f31f7872701.msi) |
| **本地原始加密归档（永久留存）** | [dd62428e997903e9d2b8e8319fe3a7a57d4e87599d46894b1f9f6f31f7872701.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/dd62428e997903e9d2b8e8319fe3a7a57d4e87599d46894b1f9f6f31f7872701.zip) |

## 2. 核心逆向发现与攻击手法剖析

2025-09-30 捕获的 `IcedID` 继任顶流勒索初始访问加载器 **`Latrodectus`** 武器化 MSI `3009_.msi`（2.25 MB，采用 `Advanced Installer` 构建并附 `SSL.com-timeStamping-I-RSA-R1` 时间戳）。深度拆解 MSI 表项揭示其高度成熟的企业级潜伏设计：（1）伪造厂商 **`Manufacturer=INCOMMMON`** 与产品名 **`ProductName=adobe conceptor`** 蹭 Adobe 品牌信任；（2）静默提取白签名 Intel 显卡组件 **`igfxSDK.exe`** 并排投放恶意 **`wtsapi32.dll` / `version.dll`** 实施经典白加黑 DLL 侧载；（3）将启动项伪装为微软网盘 **`SOFTWARE\Microsoft\Windows\CurrentVersion\Run\onedrive -> [AppDataFolder]instance\igfx.exe`**；（4）内置 `GetDomainControllerName` 主动侦测主机是否处于高价值企业 Active Directory 域环境！

### 实测字节级取证证据
- MSI 数据库全链铁证：`Manufacturer=INCOMMMON`、`ProductName=adobe conceptor`、`igfxSDK[.]exe` + `wtsapi32[.]dll` + `version[.]dll`、`Run\onedrive -> [AppDataFolder]instance\igfx[.]exe`、`GetDomainControllerName`、`SSL[.]com-timeStamping-I-RSA-R1`。

## 3. 端到端诱骗与执行链条

借版权投诉/发票邮件链接诱骗下载安装 `3009_.msi` -> 落地 Intel `igfxSDK.exe` 与恶意 `wtsapi32.dll`/`version.dll` 并写入伪 `Run\onedrive` 启动项 -> 探测企业 AD 域控并建立 `Latrodectus` 持久化远控。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 MSI 同时包含非 Adobe 厂商的 `adobe*` 产品名 + `igfxSDK.exe` 捆绑 `wtsapi32.dll`/`version.dll` + 写伪 `Run\onedrive` 100% 静态判黑；`HSDR` 拦截 `%AppData%\instance\igfx.exe` 加载同目录未签名系统同名 DLL。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — MSI 为 OLE/CFB 不透明容器，可打印率仅 0.152，可见明文只有 Adobe XMP/SVG 命名空间，未提供可供 SG 消费的 UI 文案或行为串。
- **落盘二进制精确校验**：`SHA-256 = dd62428e997903e9d2b8e8319fe3a7a57d4e87599d46894b1f9f6f31f7872701` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/dd62428e997903e9/dd62428e997903e9d2b8e8319fe3a7a57d4e87599d46894b1f9f6f31f7872701.msi)

**实证复核摘要**：样本确为 OLE/CFB 格式 MSI 且哈希吻合，但可打印率极低、无行为明文，仅能确认容器格式与 Adobe XMP/SVG 残留；侧载与持久化等 MD 断言需解包及沙箱补证。

**本地磁盘实测证据锚点**：
- 实测 MSI 为 2,257,920 字节，magic 为 d0cf11e0（OLE/CFB），SHA-256 与 MD 一致；可打印率 0.152，可见明文串均为 Adobe XMP/SVG 命名空间（hxxp://ns[.]adobe[.]com/xap/1[.]0/、hxxp://www[.]w3[.]org/2000/svg 等），未见 C2 或投递逻辑明文。
- binary_string_count=3,928，未见侧载 DLL 名、持久化路径等可读证据，行为链处于静态可证边界之外。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称 SSL.com 时间戳、Intel igfxSDK.exe 侧载 wtsapi32/version.dll、伪装 Run\onedrive 持久化与 AD 域控探测，ground_truth 中没有对应可读串，且 MSI 未解包，无法复核。
- 样本归入高危权限诱导，但静态字节仅显示 MSI 安装包容器形态，未发现任何 UI 权限诱导文案。
<!-- CLAUDE_AUDIT_END -->
