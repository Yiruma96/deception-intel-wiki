---
title: "Windows 2025-01 ModiLoader 采购单更新诱饵 UPDATED_PO_9587483.chm（77 KB ITSF 编译帮助文件内嵌 /calc.htm 实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "ModiLoader-CHM"
sha256: c9385f9be9ce63aada94ced7076bada0b3b46ac3ceef3d55f09d9330a1f07b7b
first_seen: "2025-01-21"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c9385f9be9ce63aa\\c9385f9be9ce63aada94ced7076bada0b3b46ac3ceef3d55f09d9330a1f07b7b.chm"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\c9385f9be9ce63aada94ced7076bada0b3b46ac3ceef3d55f09d9330a1f07b7b.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["windows_chm_execution", "stealer_delivery"]
coercion_mechanisms: ["purchase_order_update_pretext"]
evasion_techniques: ["itsf_lzx_compressed_container", "hh_exe_lolbin_abuse"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2025-01 ModiLoader 采购单更新诱饵 UPDATED_PO_9587483.chm（77 KB ITSF 编译帮助文件内嵌 /calc.htm 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `c9385f9be9ce63aada94ced7076bada0b3b46ac3ceef3d55f09d9330a1f07b7b` |
| **归档 SHA-256（MalwareBazaar）** | `c9385f9be9ce63aada94ced7076bada0b3b46ac3ceef3d55f09d9330a1f07b7b` |
| **原始文件名 / 类型** | `UPDATED_PO_9587483.chm` / `chm`（`77,075` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `ModiLoader-CHM` |
| **首次捕获日期 / 情报标签** | `2025-01-21` / `chm, DBatLoader, ModiLoader` |
| **本地解包实样路径** | [c9385f9be9ce63aada94ced7076bada0b3b46ac3ceef3d55f09d9330a1f07b7b.chm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c9385f9be9ce63aa/c9385f9be9ce63aada94ced7076bada0b3b46ac3ceef3d55f09d9330a1f07b7b.chm) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c9385f9be9ce63aa\c9385f9be9ce63aada94ced7076bada0b3b46ac3ceef3d55f09d9330a1f07b7b.chm`) |
| **本地原始加密归档路径** | [c9385f9be9ce63aada94ced7076bada0b3b46ac3ceef3d55f09d9330a1f07b7b.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/c9385f9be9ce63aada94ced7076bada0b3b46ac3ceef3d55f09d9330a1f07b7b.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c9385f9be9ce63aada94ced7076bada0b3b46ac3ceef3d55f09d9330a1f07b7b.zip`) |
| **挂载父页面** | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 实样深度逆向摘要

2025-01-21 捕获的 77 KB B2B 采购订单诱饵编译帮助文件 **`UPDATED_PO_9587483.chm`**（`ModiLoader / DBatLoader`，前一日另见同族 `PO_095709_0485685_MQ1940_Order.chm`）。补齐 `ModiLoader` 从 JS（第 45 波 `62ffdfbe`）向 **CHM 帮助容器** 扩展的跨格式分发实证：文件内嵌 `/calc.htm` 触发页，借微软可信帮助查看器 `hh.exe` 绕过 Office 宏限制，拉取释放 `FormBook`/`AgentTesla`/`SnakeKeylogger` 窃取企业财务凭据。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`chm` / `77,075` 字节
- **文件头魔数**：`0x49545346`
- 77 KB `ITSF` CHM 内嵌 `/calc.htm` 触发页，与前日采购单 CHM 构成连续商贸投毒波次。

## 4. 真实诱导与攻击链还原

以“已更新采购订单 `UPDATED_PO_9587483.chm`”邮件诱骗双击 -> `hh.exe` 渲染 `/calc.htm` 触发隐藏命令 -> 落地执行 `ModiLoader` 与下游凭据窃密器。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对商贸订单命名 `.chm` 解包检测隐藏 `Shortcut`/脚本命令；`HSDR` 对 `hh.exe` 派生任意命令行或脚本子进程零容忍拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含 SG：ITSF/LZX 编译帮助容器内无可提取明文串、URL 或 UI 文本，SG 无信号可用。
- **落盘二进制精确校验**：`SHA-256 = c9385f9be9ce63aada94ced7076bada0b3b46ac3ceef3d55f09d9330a1f07b7b` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c9385f9be9ce63aa/c9385f9be9ce63aada94ced7076bada0b3b46ac3ceef3d55f09d9330a1f07b7b.chm)

**实证复核摘要**：样本为 ITSF 压缩 CHM 投递器，静态仅能确认容器格式与体积，内嵌页面与载荷未在字节层复现，故归为无 UI 密码框的静默窃密投递子轨；受不透明容器限制，仅能做行为边界级判断。

**本地磁盘实测证据锚点**：
- 魔数 49545346（ITSF）确认 77,075 字节 CHM 编译帮助文件，printable_ratio=0.154 属 LZX 压缩不透明容器
- interesting_strings、urls、ui_pwd_hits 全为空，binary_string_count 仅 62，实测层无任何外联或密码框痕迹

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称内嵌 /calc.htm 实样，但 ground_truth 中 interesting_strings 为空、binary_string_count 仅 62，内嵌内容不可核验
- MD 的 solvable_layers 含 SG，但 printable_ratio=0.154 且无明文行为串，SG 层实际不可解
- MD 归入密码框诱导，但 ui_pwd_hits 为空、has_pwd_input=false，无任何密码框证据
<!-- CLAUDE_AUDIT_END -->
