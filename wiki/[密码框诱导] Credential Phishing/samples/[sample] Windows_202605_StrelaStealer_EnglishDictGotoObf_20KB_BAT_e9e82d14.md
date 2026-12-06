---
title: "Windows 2026-05 StrelaStealer 同日异构英文词典 goto 混淆批处理 29528552611183566.bat（20 KB 伪散文跳转抗检测实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "StrelaStealer-DictGoto-BAT"
sha256: "e9e82d14538b830fe0b04aeaa4f1c07eed6fb38187d915bb18112b18fc98c1fe"
first_seen: "2026-05-21"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e9e82d14538b830f\e9e82d14538b830fe0b04aeaa4f1c07eed6fb38187d915bb18112b18fc98c1fe.bat"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\e9e82d14538b830fe0b04aeaa4f1c07eed6fb38187d915bb18112b18fc98c1fe.zip"
parent_page: "[事件] StrelaStealer 欧洲本地化假发票ZIP与WebDAV无文件邮箱凭据窃密木马.md"
attack_surface: ["Windows-Batch-Goto-Obfuscation", "Windows-Outlook-Thunderbird-Mail-Theft"]
coercion_mechanisms: ["numeric-invoice-archive-batch-execution"]
evasion_techniques: ["20kb-english-dictionary-goto-label-chaff", "same-day-multi-engine-crypter-ab-testing"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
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
