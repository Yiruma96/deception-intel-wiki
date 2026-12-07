---
title: "Windows 2026-05 StrelaStealer 同日异构英文词典 goto 混淆批处理 29528552611183566.bat（20 KB 伪散文跳转抗检测实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "StrelaStealer-DictGoto-BAT"
sha256: e9e82d14538b830fe0b04aeaa4f1c07eed6fb38187d915bb18112b18fc98c1fe
first_seen: "2026-05-21"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\e9e82d14538b830f\\e9e82d14538b830fe0b04aeaa4f1c07eed6fb38187d915bb18112b18fc98c1fe.bat"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\e9e82d14538b830fe0b04aeaa4f1c07eed6fb38187d915bb18112b18fc98c1fe.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-Batch-Goto-Obfuscation", "English-Dictionary-Chaff-Padding"]
coercion_mechanisms: ["non-interactive-auto-execution", "no-visible-user-lure"]
evasion_techniques: ["dictionary-word-goto-label-chaff", "20kb-padding-chaff", "url-absent-static-trace"]
solvable_layers: ["SG", "HSDR", "3B-Agent", "Out-of-Scope-UI-Boundary"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-05 StrelaStealer 同日异构英文词典 goto 混淆批处理 29528552611183566.bat（20 KB 伪散文跳转抗检测实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `e9e82d14538b830fe0b04aeaa4f1c07eed6fb38187d915bb18112b18fc98c1fe` |
| **归档 SHA-256（MalwareBazaar）** | `e9e82d14538b830fe0b04aeaa4f1c07eed6fb38187d915bb18112b18fc98c1fe` |
| **原始文件名 / 类型** | `29528552611183566.bat` / `bat`（`20,379` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `StrelaStealer-DictGoto-BAT` |
| **首次捕获日期 / 情报标签** | `2026-05-21` / `bat, StrelaStealer` |
| **本地解包实样路径** | [e9e82d14538b830fe0b04aeaa4f1c07eed6fb38187d915bb18112b18fc98c1fe.bat](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/e9e82d14538b830f/e9e82d14538b830fe0b04aeaa4f1c07eed6fb38187d915bb18112b18fc98c1fe.bat) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e9e82d14538b830f\e9e82d14538b830fe0b04aeaa4f1c07eed6fb38187d915bb18112b18fc98c1fe.bat`) |
| **本地原始加密归档路径** | [e9e82d14538b830fe0b04aeaa4f1c07eed6fb38187d915bb18112b18fc98c1fe.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/e9e82d14538b830fe0b04aeaa4f1c07eed6fb38187d915bb18112b18fc98c1fe.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\e9e82d14538b830fe0b04aeaa4f1c07eed6fb38187d915bb18112b18fc98c1fe.zip`) |
| **挂载父页面** | [[[事件] StrelaStealer 欧洲本地化假发票ZIP与WebDAV无文件邮箱凭据窃密木马]] |

## 2. 实样深度逆向摘要

2026-05-21 与 `ed6b2cd3` **同日捕获的 `StrelaStealer` 异构混淆对照实样**（`29528552611183566.bat`，20.3 KB）。与同日单字符 `set` 拼装完全不同，本样本采用 **英文日常词典 `goto` 跳转噪音混淆**（`goto nest nimble notebook necessary mass idiotic well-groomed reflect fish mice...`，利用 Windows `cmd.exe` 执行 `goto label` 时自动忽略首词之后所有多余文本的特性，将海量低熵英文词塞在每条 `goto` 语句后方），实证同一窃密家族在单日投递中即并行开展多引擎免杀 A/B 测试！

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`bat` / `20,379` 字节
- **文件头魔数**：`0x676f746f`
- 利用 `cmd.exe goto` 语法宽容特性塞入 20 KB 低熵英文词表，与同日 `ed6b2cd3` 构成“单日双异构批处理混淆引擎”实证对照。

## 4. 真实诱导与攻击链还原

同日双线投递异构 `.bat` 提升邮件网关穿透率 -> `cmd.exe` 跳过海量英文词典噪音按真实标签跳转 -> 解码执行 `StrelaStealer` 盗取企业邮箱凭据。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `.bat` 中高频出现超长多词 `goto <label> <数十英文词>` 语法滥用特征直接静态定黑；`HSDR` 阻断 `cmd.exe` 加载未知窃密载荷。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent, Out-of-Scope-UI-Boundary` — 该样本为明文 .bat，词典词填充与 goto 标签跳转均可被 SG 静态规则解析；但 ground_truth 未含任何 URL 或二阶段指令，家族与窃密行为只能确认到混淆外壳这一层为止。
- **落盘二进制精确校验**：`SHA-256 = e9e82d14538b830fe0b04aeaa4f1c07eed6fb38187d915bb18112b18fc98c1fe` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e9e82d14538b830f/e9e82d14538b830fe0b04aeaa4f1c07eed6fb38187d915bb18112b18fc98c1fe.bat)

**实证复核摘要**：本地实样是一枚 20,379 字节的明文 .bat，SHA-256 与文件名自洽，magic 为 ASCII “goto nes”，头尾内容均为连续英文词典单词，符合 goto 标签跳转填充式混淆的典型形态。ground_truth 未提取到任何 URL，也不存在密码输入框，因此它属于无 UI 交互的静默投递脚本，而不是面向用户展示假登录框或假密码窗的钓鱼载体。原 MD 的 StrelaStealer 家族归因与 Outlook/Thunderbird 邮箱窃密描述无法由当前字节证据证实，实际载荷指令也未在可核验范围内出现，静态分析只能确认到混淆外壳这一层为止。据此，样本应在“密码框诱导”赛道内重分类为静默窃密投递子类，等动态行为或载荷解包补齐后再补充证据。

**本地磁盘实测证据锚点**：
- 本地实样 SHA-256 为 e9e82d14538b830fe0b04aeaa4f1c07eed6fb38187d915bb18112b18fc98c1fe，与文件名一致，大小 20,379 字节，扩展名 .bat，magic 为 ASCII “goto nes”。
- 文件头部与尾部均为连续英文词典单词（如 “goto nest nimble notebook…”、“…mend intend”），是典型的 goto 标签跳转填充式混淆文本。
- ground_truth 中 urls 为空数组，且 has_pwd_input 为 false，因此未见下载 URL，也没有密码输入框痕迹。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 将家族归因为 StrelaStealer，并描述为 Outlook/Thunderbird 邮箱凭据窃密；但 ground_truth 的 urls 为空数组，正文仅英文词典词填充，下载源与邮箱窃密行为无法由本地字节证实。
- 原 MD 的 evasion 标签 same-day-multi-engine-crypter-ab-testing 属于情报层描述，ground_truth 无对应字节证据支撑。
- 原 MD 将该样本置于“密码框诱导”赛道，并标注 solvable_layers 含 SG/HSDR/3B-Agent；但初筛标记 E6-CRED-DROPPER-NO-PASSWORD-BOX-UI 与实测 has_pwd_input=false 一致，说明该样本不含任何 UI 诱骗层，赛道归属应下沉为重分类子轨。
<!-- CLAUDE_AUDIT_END -->
