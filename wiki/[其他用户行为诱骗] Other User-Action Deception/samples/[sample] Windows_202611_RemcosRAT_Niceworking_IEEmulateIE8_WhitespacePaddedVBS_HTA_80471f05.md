---
type: sample-analysis
title: "Windows 2026-11 RemcosRAT 兼容模式 HTA 载荷 niceworking.hta（IE=EmulateIE8 强降级渲染 + 250 空格拉伸超长 VBScript 变量混淆实样）"
track: 其他用户行为诱骗
platform: Windows
family: "RemcosRAT-EmulateIE8-HTA"
sha256: 80471f058c53e11aa44ebdcd1dfe9c91d946bac64cac2091d7b81bb6e1332ed1
sample_date: "2026-11-26"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/80471f058c53e11a/80471f058c53e11aa44ebdcd1dfe9c91d946bac64cac2091d7b81bb6e1332ed1.hta"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/80471f058c53e11aa44ebdcd1dfe9c91d946bac64cac2091d7b81bb6e1332ed1.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-HTA-MSHTA-Execution", "Script-Based-Loader"]
coercion_mechanisms: ["hta-direct-launch"]
evasion_techniques: ["ie-emulateie8-engine-downgrade", "mixed-case-tag-obfuscation", "long-random-identifier-obfuscation"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本为明文 HTML/HTA 与 VBScript 脚本，无编译封装或加密，脚本层可被 SG 直接静态解析，故保留该层。
- **落盘二进制精确校验**：`SHA-256 = 80471f058c53e11aa44ebdcd1dfe9c91d946bac64cac2091d7b81bb6e1332ed1` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/80471f058c53e11a/80471f058c53e11aa44ebdcd1dfe9c91d946bac64cac2091d7b81bb6e1332ed1.hta)

**实证复核摘要**：该样本经本地字节核验，是 16,805 字节的 HTML/HTA 文本，包含 IE=EmulateIE8 兼容性降级声明和大小写混写的 VBScript 脚本块，变量名被伪随机化拉长，尾部以混淆的 `self.close` 关闭窗口，符合脚本型投递器的手工混淆特征。然而，ground_truth 未提取到任何 URL 或域名，也未见下载、Shell 执行或权限请求等行为字节，因此无法凭现有取证数据确认其最终载荷为 RemcosRAT，也无法验证它与相关事件页的关联。原 MD 的家族归属以及“250 空格填充”的描述属于超出实测证据的推断，应回退为待核验项，并按实测字节重写证据段。

**本地磁盘实测证据锚点**：
- 文件 magic 为 `3c21444f43545950`（即 `<!DOCTYP`），大小为 16,805 字节，actual_sha256 与文件名一致，确认它是纯文本 HTML/HTA 载体，并非编译二进制。
- text_head 实测包含 `<meta http-equiv="X-UA-Compatible" content="IE=EmulateIE8">` 以及大小写混写的 `<SCript LAnguage="vBSCRIpT">`，其后紧跟一个超长的随机大小写标识符，属于典型的手工 VBScript 混淆。
- text_tail 以 `= noThINg sElf[.]ClOsE </script>` 收尾，这是混淆后的 HTA 窗口关闭写法；同时 ground_truth 的 urls 列表为空，has_pwd_input 为 false。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 的标题写的是“250 空格拉伸超长变量”，但实测的 text_head 显示的是单个超长随机大小写标识符，没有看到 250 个空格填充；全文是否另有空格拉伸需要另行核验，现有证据不足以支持这一描述。
- ground_truth 中 urls 字段为空，未提取到任何 C2、下载或载荷 URL；原 MD 将其归属为 RemcosRAT，并关联到“假发票 tar.lz / DBatLoader 绕过 UAC”事件页，但当前字节证据无法支撑这一家族归属和事件关联。
- 原 MD 记录原始文件名为 niceworking.hta，但落盘后的实样文件名已改为 SHA-256.hta，ground_truth 中没有保留原始文件名，因此该字段无法复核。
- 实样的 has_pwd_input 为 false，未见任何假密码框、登录表单或覆盖层结构；它位于“高危权限诱导”目录下，但更接近脚本型投递器，与 UI 诱骗类特征不符。
<!-- CLAUDE_AUDIT_END -->
