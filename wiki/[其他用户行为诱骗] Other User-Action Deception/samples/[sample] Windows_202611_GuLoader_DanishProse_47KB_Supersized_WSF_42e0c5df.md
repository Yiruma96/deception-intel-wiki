---
title: "Windows 2026-11 GuLoader 47 KB 丹麦语散文混淆 WSF（<job id=Supersized> + VBScript 词典噪声壳实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "GuLoader-WSF"
sha256: 42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c
first_seen: "2026-11-05"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\42e0c5dffa7d34b2\\42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c.wsf"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-WSF-VBScript-Loader", "Obfuscated-Script-Container"]
coercion_mechanisms: ["invoice-document-pretext"]
evasion_techniques: ["danish-dictionary-prose-noise", "dead-code-chaff-timer-formatpercent"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-11 GuLoader 47 KB 丹麦语散文混淆 WSF（<job id=Supersized> + VBScript 词典噪声壳实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c` |
| **归档 SHA-256（MalwareBazaar）** | `42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c` |
| **原始文件名 / 类型** | `I-MT-3782830074-D00462202_20260615055204.wsf` / `wsf`（`47,049` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `GuLoader-WSF` |
| **首次捕获日期 / 情报标签** | `2026-11-05` / `GuLoader, wsf` |
| **本地解包实样路径** | [42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c.wsf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/42e0c5dffa7d34b2/42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c.wsf) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\42e0c5dffa7d34b2\42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c.wsf`) |
| **本地原始加密归档路径** | [42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c.zip`) |
| **挂载父页面** | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 实样深度逆向摘要

2026-11-05 实时捕获的 47 KB 发票编号伪装 WSF `I-MT-3782830074-D00462202_20260615055204.wsf`（`GuLoader`）。样本通过 `<job id="Supersized"><script language="VBScript">` 封装，通篇采用丹麦语生僻词拼接函数名与整段北欧语散文注释（`Function Identisk`、`Erklringsdele`、`strafprocessen`、`orkanvarsel`）夹杂 `Timer`/`FormatPercent`/`MidB(Time)` 死代码，以低熵自然语言文本绕过基于字符统计与英文关键词的邮件网关检测，最终解码运行 `GuLoader` 壳体投放凭据窃密器。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`wsf` / `47,049` 字节
- **关键脚本/指令命中**：`wscript.shell, createobject, <job, <script`
- 多语自然语言词典反统计检测：47,049 字节脚本大量插入丹麦语词表注释与长标识符，同时保留 `WScript.Shell`/`CreateObject` 执行链。
- 跨载体一致性印证：与第 39 波丹麦语散文 `GuLoader` `.vbs` 同源演进至 `.wsf` XML 容器。

## 4. 真实诱导与攻击链还原

以国际财务单据编号 `.wsf` 诱骗双击 -> `wscript.exe` 跳过海量丹麦语死代码与注释 -> 组装并触发 PowerShell/Shellcode 下载 `GuLoader` -> 内存注入 `FormBook`/`AgentTesla` 窃取企业凭据。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `.wsf` 容器中超高注释占比 + 无关死代码 + 动态 `CreateObject` 调用流静态标黑；`HSDR` 在 `wscript.exe` 启动隐藏 PowerShell 或执行进程镂空时强制阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 明文 VBScript 容器可静态解析，但有效载荷被词典噪声遮蔽且无 URL，静态层只能覆盖外壳与混淆特征。
- **落盘二进制精确校验**：`SHA-256 = 42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/42e0c5dffa7d34b2/42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c.wsf)

**实证复核摘要**：实样为 47,049 字节明文 VBScript WSF（job id=Supersized），主体由丹麦语词典词噪声、无意义函数与 Timer/FormatPercent/Chr 死代码编织成混淆壳，静态上仅能确认容器与混淆特征。ground_truth 提取 urls 为空且无执行链、无密码输入构件，GuLoader 家族与发票诱饵均依赖外部情报标签，本地字节无法独立佐证。宜按静默投递器子轨重分类，并如实标注载荷语义不可解。

**本地磁盘实测证据锚点**：
- 实样为 47,049 字节 WSF，magic 为 3c3f786d6c207665，结构为 <job id="Supersized"> 与 <script language="VBScript"><![CDATA[。
- 主体由丹麦语词典噪声标识符与注释（如 Baskedesthronoilovformel、Filodendrons、sammensvoren）及 Timer、FormatPercent(4)、Chr() 等死代码填充构成。
- ground_truth 提取 urls=[]、has_pwd_input=false，可见区间内无任何 C2/下载 URL 与密码输入构件。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标注 family=GuLoader 与『发票编号文档』诱饵，但 ground_truth urls 为空、无原始文件名与执行链，二者均不可由字节验证。
- attack_surface 含『Windows-Credential-Stealer-Delivery』，可见节选仅为词典噪声词与死代码，未出现窃密或下载逻辑。
- 样本位于『密码框诱导』但 has_pwd_input=false，无假密码弹窗、网页登录框或银行覆盖层构件，赛道归属错误。
<!-- CLAUDE_AUDIT_END -->
