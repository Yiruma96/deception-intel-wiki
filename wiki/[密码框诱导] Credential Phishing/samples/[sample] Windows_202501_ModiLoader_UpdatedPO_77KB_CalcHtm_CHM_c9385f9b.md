---
title: "Windows 2025-01 ModiLoader 采购单更新诱饵 UPDATED_PO_9587483.chm（77 KB ITSF 编译帮助文件内嵌 /calc.htm 实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "ModiLoader-CHM"
sha256: "c9385f9be9ce63aada94ced7076bada0b3b46ac3ceef3d55f09d9330a1f07b7b"
first_seen: "2025-01-21"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c9385f9be9ce63aa\c9385f9be9ce63aada94ced7076bada0b3b46ac3ceef3d55f09d9330a1f07b7b.chm"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c9385f9be9ce63aada94ced7076bada0b3b46ac3ceef3d55f09d9330a1f07b7b.zip"
parent_page: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
attack_surface: ["Windows-CHM-CompiledHelp-Execution", "Windows-Credential-Stealer-Delivery"]
coercion_mechanisms: ["updated-purchase-order-b2b-pretext"]
evasion_techniques: ["itsf-chm-lzx-compressed-container", "hh-exe-trusted-windows-viewer-abuse"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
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
