# [sample] Windows 2026-02 朝鲜 APT37（ScarCruft）ROKRAT 韩国 Hangul .hwp v5 复合文档实样（伪标 .xls，内嵌 BIN0002–0004.OLE + DefaultJScript 实样）

* **攻击类型**：Windows 定向渗透 · Hancom Hangul `.hwp` v5 复合文档内嵌多 OLE 对象与 JScript 脚本投递 `ROKRAT` 远控
* **活跃时间与地区**：2026-02-26 捕获 · 朝鲜国家背景组织 `APT37`（又名 `ScarCruft` / `RedEyes`）定向针对韩国政界、智库、记者与脱北者群体 · 单包实样体积 `797,696` 字节（797 KB）
* **涉事软件与样本**：恶意组织 `APT37`（`ScarCruft` / `RedEyes`），主力远控家族 `ROKRAT`（家族标签 `APT37-ROKRAT-HWP-OLE`）；目标宿主软件 `Hancom Office`（`Hwp.exe`）；原始样本名 `f13a4834e3e1613857b84a1203e2e182.xls`（样本库误标 `.xls`，OLE2 复合文档实为标准 Hancom Hangul `.hwp` v5 文档）；内嵌流与脚本标识 `HWP Document File`、`BinData/BIN0001.png`、`BIN0002.OLE`、`BIN0003.OLE`、`BIN0004.OLE`、`Scripts/JScriptVersion`、`Scripts/DefaultJScript`；SHA-256：`5c2f0ca1465c486d53c4e64fe11f234da2dd26bb2767e36a72d122729d8e2f07`；本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT37-ROKRAT-HWP-OLE_5c2f0ca1465c_5c2f0ca1465c486d53c4e64fe11f234da2dd26bb2767e36a72d122729d8e2f07.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/APT37-ROKRAT-HWP-OLE_5c2f0ca1465c486d.xls`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：韩语时政题材 .hwp 复合文档定向投递

* **行为序列与强迫交互**：
  1. `APT37`（`ScarCruft` / `RedEyes`）以韩语时政或涉朝评论题材的 Hangul `.hwp` 文档作为诱饵附件，定向投递给韩国政界、智库、记者与脱北者群体。
  2. 样本采用韩国本土高频使用的 Hancom Hangul v5 复合文档格式（在部分公开归档中扩展名误标为 `.xls`），依托目标群体的日常办公格式习惯降低防备。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：Hancom Office 打开与内嵌 OLE / JScript 触发

* **行为序列与强迫交互**：
  1. 受害者使用 Hancom Office（`Hwp.exe`）打开诱饵文档。
  2. 文档借助内部 `BinData` 中连续嵌入的三个原生 OLE 对象（`BIN0002.OLE`、`BIN0003.OLE`、`BIN0004.OLE`）以及 `Scripts/DefaultJScript` 脚本流，结合关联漏洞或交互点击诱骗触发恶意载荷释放。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：内存加载 ROKRAT 后门与合法云盘 C2 窃密

* **行为序列与强迫交互**：
  1. 触发后在受感染主机中释放并内存加载 `ROKRAT` 远控后门。
  2. 后门借助合法云盘服务作为 C2 通道，隐蔽回传主机情报与敏感文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OLE2 容器与扩展名伪装特征**：
  * 实样体积 `797,696` 字节，文件头魔数为 `d0cf11e0`（OLE2 复合文档结构）；虽然归档扩展名标记为 `.xls`，但字节级 OLE2 流结构为标准 Hancom Hangul `.hwp` v5 复合文档。
  * 由于 OLE2 流内存在压缩与二进制封装，样本整体可打印字符比率较低（`printable_ratio=0.143`），具体执行逻辑隐藏于不透明二进制流内部。
* **HWP v5 流结构与内嵌对象证据**：
  * 命中 `HWP Document File` 格式签名，包含 `FileHeader`、`HwpSummaryInformation`、`DocInfo`、`BodyText/Section0`、`PrvImage` / `PrvText` 等标准流目录。
  * `BinData` 内嵌对象：`BIN0001.png`、`BIN0002.OLE`、`BIN0003.OLE`、`BIN0004.OLE`。
  * 脚本流标识：`Scripts/JScriptVersion` 与 `Scripts/DefaultJScript`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * （原文未附外部网页报告链接，本档案依据关联事件主线及本地样本静态分析整理）
* **真实下载样本**：
  * MalwareBazaar（`SHA-256`）：[`5c2f0ca1465c486d53c4e64fe11f234da2dd26bb2767e36a72d122729d8e2f07`](https://bazaar.abuse.ch/sample/5c2f0ca1465c486d53c4e64fe11f234da2dd26bb2767e36a72d122729d8e2f07/)
  * 本地样本总库（原始归档）：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT37-ROKRAT-HWP-OLE_5c2f0ca1465c_5c2f0ca1465c486d53c4e64fe11f234da2dd26bb2767e36a72d122729d8e2f07.zip`
  * 本地样本总库（解压载荷）：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/APT37-ROKRAT-HWP-OLE_5c2f0ca1465c486d.xls`
