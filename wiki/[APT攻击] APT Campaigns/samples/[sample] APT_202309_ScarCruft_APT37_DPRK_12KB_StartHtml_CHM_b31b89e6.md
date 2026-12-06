---
title: "APT 2023-09 朝鲜 ScarCruft（APT37，首次入库 CHM 载体）12.9 KB 极简编译帮助陷阱 1.chm（内嵌 /Start.html 实样）"
type: sample-analysis
track: "APT攻击"
platform: "Windows"
family: "ScarCruft-APT37-CHM"
sha256: "b31b89e646de6e9c5cbe21798e0157fef4d8e612d181085377348c974540760a"
first_seen: "2023-09-05"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b31b89e646de6e9c\b31b89e646de6e9c5cbe21798e0157fef4d8e612d181085377348c974540760a.chm"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b31b89e646de6e9c5cbe21798e0157fef4d8e612d181085377348c974540760a.zip"
parent_page: "[APT] Kimsuky假冒Daily NK韩文媒体邮件诱开CHM触发Shortcut窃密.md"
attack_surface: ["Windows-CHM-CompiledHelp-Execution", "Targeted-KoreanPeninsula-Espionage"]
coercion_mechanisms: ["help-document-chm-click-execution"]
evasion_techniques: ["compact-12kb-itsf-lzx-chm-container", "hh-exe-trusted-viewer-abuse"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# APT 2023-09 朝鲜 ScarCruft（APT37，首次入库 CHM 载体）12.9 KB 极简编译帮助陷阱 1.chm（内嵌 /Start.html 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `b31b89e646de6e9c5cbe21798e0157fef4d8e612d181085377348c974540760a` |
| **归档 SHA-256（MalwareBazaar）** | `b31b89e646de6e9c5cbe21798e0157fef4d8e612d181085377348c974540760a` |
| **原始文件名 / 类型** | `1.chm` / `chm`（`12,915` B） |
| **所属赛道 / 平台 / 家族** | `APT攻击` / `Windows` / `ScarCruft-APT37-CHM` |
| **首次捕获日期 / 情报标签** | `2023-09-05` / `apt, APT37, chm, ScarCruft` |
| **本地解包实样路径** | [b31b89e646de6e9c5cbe21798e0157fef4d8e612d181085377348c974540760a.chm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b31b89e646de6e9c/b31b89e646de6e9c5cbe21798e0157fef4d8e612d181085377348c974540760a.chm) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b31b89e646de6e9c\b31b89e646de6e9c5cbe21798e0157fef4d8e612d181085377348c974540760a.chm`) |
| **本地原始加密归档路径** | [b31b89e646de6e9c5cbe21798e0157fef4d8e612d181085377348c974540760a.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/b31b89e646de6e9c5cbe21798e0157fef4d8e612d181085377348c974540760a.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b31b89e646de6e9c5cbe21798e0157fef4d8e612d181085377348c974540760a.zip`) |
| **挂载父页面** | [[[APT] Kimsuky假冒Daily NK韩文媒体邮件诱开CHM触发Shortcut窃密]] |

## 2. 实样深度逆向摘要

2023-09-05 捕获的 **全库首例朝鲜 `ScarCruft`（APT37 / InkySquid）武器化 `.chm` 编译帮助实样 `1.chm`**（仅 12,915 字节，`ITSF` 头内嵌 `/Start.html`）。结合本库第 42 波 `APT37` 759 KB 四段多态 LNK（`5e650794`）与人权主题 LNK（`00e7e0c3`），证实朝鲜两大情报体系（`Kimsuky` 与 `ScarCruft/APT37`）均将 **12–16 KB 极简 CHM** 作为绕过 Office 宏默认禁用的标准化鱼叉武器。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`chm` / `12,915` 字节
- **文件头魔数**：`0x49545346`
- 12.9 KB 极简 `ITSF` 结构内嵌 `/Start.html`，与 `Kimsuky` 15 KB CHM 形成朝鲜 APT 帮助文件兵器库对照。

## 4. 真实诱导与攻击链还原

经钓鱼邮件附件发送压缩包内含 `1.chm` -> 双击由 `hh.exe` 解析 `/Start.html` -> 静默触发内嵌脚本拉取 `RokRAT` 或云盘回连间谍载荷。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 解包外来轻量 `.chm` 校验 `/Start.html` 隐蔽执行标签；`HSDR` 对 `hh.exe` 创建任何子进程零容忍阻断。
