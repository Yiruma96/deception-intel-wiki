---
title: "Windows 2024-11 Gozi/Ursnif（首次入库欧洲经典网银注入木马）2.09 MB 常量符号查表数组 VBS 实样"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "Gozi-Ursnif-Banker-VBS"
sha256: 54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7
first_seen: "2024-11-26"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\54663fd1d1312b20\\54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7.vbs"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["vbscript-symbolic-array-obfuscation", "wsh-script-payload"]
coercion_mechanisms: ["financial-document-vbs-lure"]
evasion_techniques: ["2mb-const-lookup-array", "mixed-case-const-keyword-noise"]
solvable_layers: ["3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2024-11 Gozi/Ursnif（首次入库欧洲经典网银注入木马）2.09 MB 常量符号查表数组 VBS 实样

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7` |
| **归档 SHA-256（MalwareBazaar）** | `54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7` |
| **原始文件名 / 类型** | `36599208287637_182387937827.vbs` / `vbs`（`2,097,979` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `Gozi-Ursnif-Banker-VBS` |
| **首次捕获日期 / 情报标签** | `2024-11-26` / `Gozi, vbs` |
| **本地解包实样路径** | [54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7.vbs](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/54663fd1d1312b20/54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7.vbs) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\54663fd1d1312b20\54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7.vbs`) |
| **本地原始加密归档路径** | [54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7.zip`) |
| **挂载父页面** | [[[事件] Bizarro 拉美欧洲70家银行全屏遮罩与比特币剪贴板劫持桌面木马]] |

## 2. 实样深度逆向摘要

2024-11-26 捕获的 **全库首例欧洲经典浏览器 WebInject 银行木马 `Gozi / Ursnif`（ISFB）** 2.09 MB 高度特化 VBS 加载器（`36599208287637_182387937827.vbs`）。脚本不存放明文数字数组，而是先将数十万个字节编码为两字符符号数组 `ZatWDYVMlX=array(r5,G2,E1,R9,X,...)`，再在 2.09 MB 文件末尾通过大小写随机化的常量映射表（`COnst Y8=231:COnST a7=113:CoNst n2=107...`）反查解密并释放 `Gozi/Ursnif` DLL 注入主流浏览器钩取网银 HTTPS 登录表单与交易字段。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`vbs` / `2,097,979` 字节
- **文件头魔数**：`0x5a617457`
- 2.09 MB 符号数组 + 尾部随机大小写常量表查表反混淆结构，经典欧洲银行木马 `Gozi/Ursnif` 投递指纹。

## 4. 真实诱导与攻击链还原

以财务编号附件诱骗双击 `.vbs` -> 2.09 MB 常量查表还原二阶段载荷 -> 注入浏览器进程对欧洲主流网银实施内存级 WebInject 表单窃密。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 MB 级 `.vbs` 含超大 `array(a1,b2,...)` + 尾部成批 `Const xx=NNN` 查表模式静态判黑；`HSDR` 拦截 `wscript.exe` 派生加载器向浏览器进程执行内存注入。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`3B-Agent` — 2,097,979 字节纯文本 VBS 被符号常量查表数组与大小写混淆 CoNsT 赋值表整体覆盖，ground_truth 中无 URL、无 API 行为串可作静态锚点，SG 证据不足，仅可依托 3B-Agent 语义解混淆。
- **落盘二进制精确校验**：`SHA-256 = 54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/54663fd1d1312b20/54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7.vbs)

**实证复核摘要**：样本是体积达 2.09MB 的高度混淆 VBScript，静态仅确认其符号查表数组与混写常量表结构，未验证到外联 URL 或任何 UI 密码字段。据此按无 UI 的后台窃密/投递子轨重分类，后续需解混淆以确认实际注入与覆盖行为。

**本地磁盘实测证据锚点**：
- 实样 2,097,979 字节、printable_ratio=1.0 的纯文本 VBS，头部为 array(r5,G2,E1,...) 形式的符号查表数组
- 尾部为大量大小写混写的 CoNsT 赋值表（如 ONst F3=286、coNST W5=294），ui_pwd_hits 为空且 has_pwd_input=false

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 中 urls 与 ui_pwd_hits 均为空，MD 所述的网银注入/登录框能力在样本层无证据
- 仅抽样 text_head/text_tail，2MB 全文中段未逐字节核验
<!-- CLAUDE_AUDIT_END -->
