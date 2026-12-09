# [sample] 巴基斯坦 APT36（Transparent Tribe）5.35 MB 自包含武器化表格 .xls（xl/embeddings 内暗藏双 ZIP + 5.23 MB RAR5 + Shell.Application.CopyHere 离线释放实样）

* **攻击类型**：APT 定向鱼叉投递 · OOXML 宏启用诱骗与容器内嵌套多格式归档（ZIP / RAR5）离线释放远控木马
* **活跃时间与地区**：2026-03-07（样本捕获入库；文档内部 `docProps/core.xml` 创建于 `2024-11-25T19:53:43Z`、内嵌诱饵表格创建于 `2024-12-03T10:36:16+02:00`） · 归属巴基斯坦国家背景组织 APT36（Transparent Tribe），面向印度及南亚国防/基础设施目标 · 原文未披露具体发案数、感染量与受害机构统计
* **涉事软件与样本**：伪装文件名 `26b8ea7bb37f273ac6d64b175fcf3f97c247a4f6f89b3dd77c279acbf443867f.xls`（实际文件格式为 OOXML ZIP 容器而非传统 BIFF8 `.xls`，体积 5,353,494 字节 / 5.35 MB） · 归属家族 `APT36-SelfContainedOLE-Excel`（关联远控 `CrimsonRAT` / `ObliqueRAT`） · 构造者元数据 `MY PC` · 内嵌伪装工程文档主题 `Indian Border Road Organization (BRO)` 基础设施联合安全审查表（`ANNEXURE-A`） · 无外联 C2 下载 URL（全离线自包含投放） · SHA-256：`26b8ea7bb37f273ac6d64b175fcf3f97c247a4f6f89b3dd77c279acbf443867f` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT36-SelfContainedOLE-Excel_26b8ea7bb37f273a_26b8ea7bb37f273ac6d64b175fcf3f97c247a4f6f89b3dd77c279acbf443867f.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/APT36-SelfContainedOLE-Excel_26b8ea7bb37f273a.xls`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：国防基建审查主题表格投递与格式伪装

* **行为序列与强迫交互**：
  1. 攻击者以印度及南亚国防、基础设施与政务统计审查为诱饵场景，向目标投递扩展名伪标为 `.xls`、体积达 5.35 MB（5,353,494 字节）的武器化 Excel 文档。
  2. 样本实际为 OOXML ZIP 容器结构（文件头 `50 4B 03 04`），内部 `xl/worksheets/sheet1.xml` 至 `sheet3.xml` 本身几乎为空表，而将用于麻痹受害者的真实业务诱饵表格封装在 `xl/embeddings/oleObject1.bin`（10,297 字节 ZIP 容器）中，内容为印度边境道路组织（Border Road Organization, BRO）在查谟和克什米尔邦（UT of J&K）Project Samark 下 Kandi 隧道及 Akhnoor-Poonch 公路项目的联合安全审查表。
* **真实诱骗原话 / 界面文案**：

> **【内嵌诱饵表格 `xl/embeddings/oleObject1.bin` 业务标题与字段原文】**
> * `"ANNEXURE-A"`（附件 A）
> * `"Joint security review of Infrastructure Projects"`（基础设施项目联合安全审查）
> * `"01. Name of Infrastructure Project: Rehabilitation and up-gradation of 02 Lane with paved shoulder from existing chainage Km 30.000 to Km 49.150 (Design Chainage KM 30.000 to Km 46.450) including design and construction of Kandi Tunnel (260 meters including approaches (Package-1) under 13 BRTF on Akhnoor-Poonch Road (NH-144-A) in the UT of J&K under Project Samark, BRO on EPC Mode."`（01. 基础设施项目名称：Project Samark 框架下 BRO 以 EPC 模式实施的查谟和克什米尔邦 Akhnoor-Poonch 公路 NH-144-A 第 13 边境道路特遣队第 1 标段两车道升级改造及 260 米 Kandi 隧道设计与施工项目）
> * `"02. Administrative Ministry of Project: - Border Road Organization (BRO) (Defence/Railways/Transport/Power etc.)"`（02. 项目主管部委：边境道路组织 BRO（国防/铁路/交通/电力等））

#### 阶段 2：诱导打开文档并点击启用宏（Enable Content）

* **行为序列与强迫交互**：
  1. 受害者在 Microsoft Excel 中打开该 `.xls` 文档后，Office 触发受保护视图或宏安全警告横幅，诱导受害者点击「启用内容 / 启用宏」以查看或交互完整表格内容。
  2. 一旦启用宏，嵌入在 `xl/vbaProject.bin`（16,384 字节 OLE2 复合文档）中的 `Workbook_Open` 事件处理函数立即自动触发。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：字符串下划线混淆拼接与 `Shell.Application.CopyHere` 离线自解压

* **行为序列与强迫交互**：
  1. 为规避网络出口监测与传统下载器 URL 特征检测，样本全程不发起任何外网载荷下载请求，而是直接拆解文档自身 `xl/embeddings/` 目录下伪装为 OLE 对象的三个多格式归档载荷：`oleObject1.bin`（ZIP，10,297 字节）、`oleObject2.bin`（ZIP，96,571 字节，内含嵌套 ZIP 文件 `WETE.bin`、`WETS.bin`、`WETT.bin`）以及 `oleObject3.bin`（RAR5 归档，5,233,687 字节 / 5.23 MB）。
  2. VBA 宏代码利用下划线插入与 `Replace` 字符串还原混淆技术，拼装出 `xl\em_be_ddi_ngs\oleOb_je_ct1.bi_n`、`xl\embe_dd_ings\ol_eOb_jec_t2.bi_n` 等内部条目路径及 `%USERPROFILE%\Downloads\` 目标目录，并调用 `Scripting.FileSystemObject`（`CopyFile`）与 `Shell.Application` 的 `Namespace` / `CopyHere` 接口，将内嵌归档复制并解压释放至本地磁盘。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：落地释放并激活 APT36 远控后门

* **行为序列与强迫交互**：
  1. 宏脚本从文档内嵌的大体积 RAR5 及多层嵌套 ZIP 归档中完成离线解压与文件重命名部署。
  2. 根据 `APT36` 同系列自包含文档投放链条，最终在受害主机本地落地执行 `CrimsonRAT` / `ObliqueRAT` 远控后门载荷，实现对涉密国防工程与政务主机的持久化控制与情报窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OOXML 容器与伪装 OLE 归档布局（实样 `26b8ea7b...xls`，5,353,494 字节）**：
  * 顶层为 15 个条目组成的 OOXML ZIP 容器（魔数 `50 4B 03 04 2D 00 00 00`），其中 `xl/embeddings/` 下三个对象均非标准 OLE2 Compound Binary（`D0 CF 11 E0`），而是直接嵌入的标准压缩归档：
```text
docProps/core.xml              -> creator: "MY PC", created: 2024-11-25T19:53:43Z
xl/vbaProject.bin              -> 16,384 bytes | magic: d0cf11e0a1b11ae1 (OLE2 VBA Macro)
xl/embeddings/oleObject1.bin   -> 10,297 bytes | magic: 504b030414000200 (ZIP: BRO ANNEXURE-A 诱饵工作簿)
xl/embeddings/oleObject2.bin   -> 96,571 bytes | magic: 504b030414000000 (ZIP: 内含 WETE.bin / WETS.bin / WETT.bin 三个二次 ZIP 包)
xl/embeddings/oleObject3.bin   -> 5,233,687 bytes | magic: 526172211a070100 (RAR5 压缩归档)
```
* **`xl/vbaProject.bin` 静态逆向关键符号与路径混淆特征**：
  * 宏模块挂载于 `ThisWorkbook` 的 `Workbook_Open` 自动执行入口，通过自定义混淆前缀（如 `folder_aiqridhvit__name`、`folder_aiqridhvit_zipfl`、`folder_aiqridhvit_finalfiledz`、`file_aiqridhvit_tair_png`）掩盖变量用途。
  * 从 `xl/vbaProject.bin` 直接提取的核心 API 与下划线切片路径字符串如下：
```text
Workbook_Open
Shell.Application
Scripting.FileSystemObject
USERPROFILE
\Downloads\
xl\em_be_ddi_ngs\oleOb_je_ct1.bi_n
xl\embe_dd_ings\ol_eOb_jec_t2.bi_n
WET_E.bi_n / WET_S.bi_n / WET_T.bi_n
CopyFile / Namespace / CopyHere / vbDirectory / vbMaximizedFocus
```
* **静态对抗特点**：
  * **零外网下载自包含架构**：5.23 MB 载荷与诱饵文件全部封装于文档内部，无任何 HTTP/HTTPS 下载 URL，规避网关及邮件安全设备对外部 payload URL 的拦截。
  * **扩展名与容器错位**：扩展名为 `.xls`，实际采用 `.xlsm`（OOXML + `vbaProject.bin`）容器；同时将 ZIP 与 RAR5 二进制流伪装为 `xl/embeddings/oleObject*.bin` 绕过只扫描传统 OLE Package 流的静态引擎。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇由原样本归档记录及本地实样静态逆向直接整理，关联父级事件档案 `wiki/[APT攻击] APT Campaigns/[APT] Transparent Tribe APT36监控招标邮件ISO镜像诱双击LNK落ObliqueRAT.md`）
* **真实下载样本**：
  * 来源池：`live_malwarebazaar` · SHA-256：`26b8ea7bb37f273ac6d64b175fcf3f97c247a4f6f89b3dd77c279acbf443867f`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT36-SelfContainedOLE-Excel_26b8ea7bb37f273a_26b8ea7bb37f273ac6d64b175fcf3f97c247a4f6f89b3dd77c279acbf443867f.zip`
  * 本地样本总库解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/APT36-SelfContainedOLE-Excel_26b8ea7bb37f273a.xls`
