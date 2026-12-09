# [sample] 巴基斯坦 APT36 1.67 MB 膨胀 LNK 与 mshta.exe 域名百分号编码绕过实样（52943356）

* **攻击类型**：APT 定向鱼叉攻击（大体积膨胀 `.lnk` 投递、`mshta.exe` 远程载荷执行与主机名 `%2E` 百分号编码绕过）
* **活跃时间与地区**：2026-02-12 情报标注首次捕获 · 巴基斯坦关联组织 `APT36`（Transparent Tribe），面向印度政府/防务目标定向投递（原文未披露具体发案数或感染量）
* **涉事软件与样本**：伪装载体 1.67 MB 膨胀快捷方式 `5294335645605429e30ebe5cecc144387ec5e424aa0661e8e615edc358afde14`（`.lnk`，`1,679,049` 字节，魔数 `0x4c000000`）；伪装图标依托 `msedge.exe` PDF 图标样式；系统执行入口 `C:\Windows\System32\mshta.exe`；威胁组织 `APT36`（Transparent Tribe），家族标签 `APT36-MshtaPercent2E-LNK`（情报关联后门 `CrimsonRAT`）；情报披露远端载荷 URL（已去活）`hxxps://santepluspharma%2Ecom/assets/js/nsa/flr/sal`（衔接 `& cl%2Eexe`）；SHA-256 `5294335645605429e30ebe5cecc144387ec5e424aa0661e8e615edc358afde14`；本地样本总库 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT36-MshtaPercent2E-LNK_529433564560_5294335645605429e30ebe5cecc144387ec5e424aa0661e8e615edc358afde14.zip` 与 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/APT36-MshtaPercent2E-LNK_5294335645605429.lnk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：文档图标伪装与膨胀快捷方式投递

* **行为序列与强迫交互**：
  1. 攻击者面向印度政府与防务相关目标投递体积膨胀至 `1,679,049` 字节（约 1.67 MB）的 `.lnk` 快捷方式文件，在界面呈现上伪装为 `msedge.exe` 关联的 PDF 文档图标样式以诱导点击。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱饵文件名或邮件话术。

#### 阶段 2：双击调用 `mshta.exe` 并借 `%2E` 编码访问远端载荷

* **行为序列与强迫交互**：
  1. 目标双击后，快捷方式调用 `C:\Windows\System32\mshta.exe` 执行远程参数。
  2. 情报分析披露其远端地址采用主机名百分号编码手法，将域名与组件名中的点号 `.` 替换为 `%2E`（`hxxps://santepluspharma%2Ecom/assets/js/nsa/flr/sal` 衔接 `& cl%2Eexe`），使 `mshta.exe` 在解析期正常访问被控医药站点载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：远程 HTA 执行与后门植入

* **行为序列与强迫交互**：
  1. 依据 `APT36` 既定攻击链，`mshta.exe` 拉取远端托管的 HTA 脚本后进一步向受害主机植入 `CrimsonRAT` 或同类远控后门实现持久化控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **非正常体积膨胀填充**：常规 Windows 快捷方式通常为数 KB，本样本被填充至 `1,679,049` 字节（魔数 `0x4c000000`），绝大部分为冗余填充数据，用以绕过基于文件大小或固定偏移的静态解析器。
* **URL 主机名百分号编码绕过与静态提取边界**：情报披露的参数通过 `%2E` 替代明文点号（`.`）击穿只匹配标准点分域名的正则与 YARA 规则；在本地纯字节字符串提取中，可直接定位 `mshta.exe` 与 `System32` 执行入口字符串，而完整编码 URL 需依赖专用 LNK 结构解析进一步还原。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本档案基于 MalwareBazaar 捕获实样与本地静态取证整理）
* **真实下载样本**：
  * MalwareBazaar：`https://bazaar.abuse.ch/sample/5294335645605429e30ebe5cecc144387ec5e424aa0661e8e615edc358afde14/`
  * 完整 SHA-256：`5294335645605429e30ebe5cecc144387ec5e424aa0661e8e615edc358afde14`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT36-MshtaPercent2E-LNK_529433564560_5294335645605429e30ebe5cecc144387ec5e424aa0661e8e615edc358afde14.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/APT36-MshtaPercent2E-LNK_5294335645605429.lnk`
  * 语料库离线归档路径：[5294335645605429e30ebe5cecc144387ec5e424aa0661e8e615edc358afde14.lnk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5294335645605429/5294335645605429e30ebe5cecc144387ec5e424aa0661e8e615edc358afde14.lnk)
