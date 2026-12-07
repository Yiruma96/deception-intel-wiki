---
type: sample-analysis
title: "Windows 2023-11 IcedID（首次入库顶级银行木马/勒索前哨）光盘映像 188_JDHSY373DE34DE.iso（打包 rundll32 + 伪装开源 wxWidgets 3.1.3 定制 DLL 侧载实样）"
track: 其他用户行为诱骗
platform: Windows
family: "IcedID-WxWidgetsDLL-ISO"
sha256: a5124f400e74fcbc68fa4f6ce7af9379bdb7a3bdcc54da85f4700ac6ef499f94
sample_date: "2023-11-28"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a5124f400e74fcbc/a5124f400e74fcbc68fa4f6ce7af9379bdb7a3bdcc54da85f4700ac6ef499f94.iso"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/a5124f400e74fcbc68fa4f6ce7af9379bdb7a3bdcc54da85f4700ac6ef499f94.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["iso-container-delivery", "binary-payload-carrier"]
coercion_mechanisms: ["numbered-document-disk-image-lure"]
evasion_techniques: ["opaque-iso-container", "zero-printable-strings"]
solvable_layers: ["HSDR"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2023-11 IcedID（首次入库顶级银行木马/勒索前哨）光盘映像 188_JDHSY373DE34DE.iso（打包 rundll32 + 伪装开源 wxWidgets 3.1.3 定制 DLL 侧载实样）

> 归属主线：`密码框诱导` | 平台：`Windows` | 家族：`IcedID-WxWidgetsDLL-ISO` | 关联事件页：[[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `a5124f400e74fcbc68fa4f6ce7af9379bdb7a3bdcc54da85f4700ac6ef499f94` |
| **归档 SHA-256（MalwareBazaar）** | `a5124f400e74fcbc68fa4f6ce7af9379bdb7a3bdcc54da85f4700ac6ef499f94` |
| **原始样本名 / 格式 / 体积** | `188_JDHSY373DE34DE.iso` / `iso` / `1,646,592` bytes |
| **捕获时间 / 家族标签** | `2023-11-28` / `IcedID` |
| **本地解压样本路径（永久留存）** | [a5124f400e74fcbc68fa4f6ce7af9379bdb7a3bdcc54da85f4700ac6ef499f94.iso](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a5124f400e74fcbc/a5124f400e74fcbc68fa4f6ce7af9379bdb7a3bdcc54da85f4700ac6ef499f94.iso) |
| **本地原始加密归档（永久留存）** | [a5124f400e74fcbc68fa4f6ce7af9379bdb7a3bdcc54da85f4700ac6ef499f94.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a5124f400e74fcbc68fa4f6ce7af9379bdb7a3bdcc54da85f4700ac6ef499f94.zip) |

## 2. 核心逆向发现与攻击手法剖析

补齐顶级银行木马与勒索初始访问生态（`Latrodectus` 前身）的 **全库首例 `IcedID`（BokBot）实样 `188_JDHSY373DE34DE.iso`**（1.64 MB）。样本利用 `.iso` 磁盘映像绕过 Windows MotW 限制，并在内部将核心恶意 DLL 深度伪装为知名跨平台 C++ 开源 GUI 库 **`wxWidgets 3.1.3`** 的定制编译动态库 **`wxmsw313ud_html_vc_x64_custom.dll`**（甚至保留完整逼真的 C++ 导出符号与调试路径 `D:\pgBuild64\wxWidgets-3.1.3\lib\vc_x64_dll\wxmsw313ud_html_vc_x64_custom.pdb`），通过 `rundll32.exe` 激活 `IcedID` 注入浏览器窃取网银凭据并为勒索团伙铺路。

### 实测字节级取证证据
- ISO 内 `rundll32` + 伪 `wxWidgets 3.1.3` DLL 铁证：提取 `rundll32[.]exe`、`wxmsw313ud_html_vc_x64_custom[.]dll`、`D:\pgBuild64\wxWidgets-3[.]1[.]3\lib\vc_x64_dll\wxmsw313ud_html_vc_x64_custom[.]pdb`（1,646,592 字节）。

## 3. 端到端诱骗与执行链条

以邮件附件/链接投递 `188_JDHSY373DE34DE.iso` 诱骗双击挂载 -> 内部 LNK 借 `rundll32.exe` 加载伪装 `wxWidgets` DLL -> 驻留并注入浏览器执行 `IcedID` 凭据盗取与内网渗透。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对下载来源 `.iso` 内包含 LNK 调用 `rundll32.exe` 加载同目录自定义 DLL 直接 100% 静态判黑；`HSDR` 阻断从新挂载虚拟光驱执行 `rundll32.exe` 加载未签名 DLL。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR` — 样本为 1,646,592 字节 ISO 不透明容器，printable_ratio=0.0，仅有 4,651 条二进制串且可读串仅 httpEquiv 与 security 标签，缺乏可用于静态规则的 URL 或行为串，不应盲标 SG。
- **落盘二进制精确校验**：`SHA-256 = a5124f400e74fcbc68fa4f6ce7af9379bdb7a3bdcc54da85f4700ac6ef499f94` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a5124f400e74fcbc/a5124f400e74fcbc68fa4f6ce7af9379bdb7a3bdcc54da85f4700ac6ef499f94.iso)

**实证复核摘要**：样本是被封装为光盘映像的二进制投递载体，静态层面只能确认 ISO 格式与极低可读字符串比例，内部 rundll32/DLL 侧载链未能字节验证。按其载体属性归入无 UI 的后台投递子轨，结论以静态元数据加行为边界为限。

**本地磁盘实测证据锚点**：
- 实样为 1,646,592 字节 ISO 容器，magic 为 0000000001680200 的镜像头，printable_ratio=0.0，visible strings 仅 httpEquiv、<security>、</security>
- ground_truth 中 urls 为空、ui_pwd_hits 为空且 has_pwd_input=false，无任何 UI 密码层证据

**自查纠偏记录（较旧版报告修正项）**：
- MD 所称 rundll32 + 伪装 wxWidgets 3.1.3 定制 DLL 侧载在 ground_truth 中无对应字符串，无法核实内部结构
- printable_ratio=0.0 属不透明容器，MD 标注的 SG 可解性缺乏静态依据
<!-- CLAUDE_AUDIT_END -->
