# [sample] Windows 2026-12 极简双扩展名 doc.pdf.wsf（303 字节同目录静默拉起 update.bat 实样）

* **攻击类型**：其他用户行为诱骗 · 双扩展名脚本伪装与同目录隐藏载荷分离执行（执行 / 防御规避）
* **活跃时间与地区**：2026-12-06 首次捕获（MalwareBazaar 归档） · 面向 Windows 桌面终端用户；具体受害地区、发案数与涉案金额未披露
* **涉事软件与样本**：
  * **伪装载体**：原档案记录交付文件名 `doc.pdf.wsf`（XML 格式 WSF 明文脚本，实测 `303` 字节 / `10` 行），用于拉起同压缩包内隐藏属性文件 `update.bat`
  * **恶意家族与网络指标**：归属标签 `DoubleExt-WSF-Sibling-Loader`；一阶段 `.wsf` 全文无任何硬编码 URL、Base64 或混淆块
  * **SHA-256**：`620ef0eb301be1807f330a1772a2543aa814ed6f0320c8cdd70af13ba1205c71`（MD5：`c737c026f34b29ed097c7b6c5913dcb1`；原始归档 ZIP SHA-256：`2bd17d38b03216cf0779896a49e875365d270ba6927bdb753962315b664dc266`，MD5：`ac83b7d623cd58ad36c1ecf74cc49691`，`487` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/DoubleExt-WSF-Sibling-Loader_620ef0eb301b_620ef0eb301be1807f330a1772a2543aa814ed6f0320c8cdd70af13ba1205c71.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/DoubleExt-WSF-Sibling-Loader_620ef0eb301be180.wsf`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：压缩包双扩展名诱饵与隐藏脚本共存投递

* **行为序列与强迫交互**：
  1. 攻击者将可见的双扩展名脚本 `doc.pdf.wsf` 与设为隐藏属性的 `update.bat` 共同打包投递；在系统默认隐藏已知扩展名状态下，`doc.pdf.wsf` 显示为常见 PDF 文档诱使受害者解压后双击打开。
* **真实诱骗原话 / 界面文案**：

> **【双扩展名文档诱饵文件名（原档案记录）】**
> * `"doc.pdf.wsf"`（仿 PDF 文档的双扩展名脚本文件）

#### 阶段 2：零特征启动器静默切换目录并拉起同级载荷

* **行为序列与强迫交互**：
  1. 用户双击后 `wscript.exe` 解析 `303` 字节明文 VBScript，读取自身脚本路径所在父目录设为工作目录，并以隐藏窗口且不等待退出的方式触发同目录下 `update.bat` 执行二阶段远控或窃密流程（本启动器无网络行为及交互弹窗）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **静态结构与对抗机制（核验自本地实样 `620ef0eb...wsf`，`303` 字节）**：
  * **动静分离与极简零特征（执行 / 防御规避）**：脚本仅声明单一 `<job>` 与标准 COM 对象（Shell 与文件系统接口），通过动态获取当前父目录将实际载荷完全委托给同级兄弟批处理文件 `update.bat`，自身规避基于 URL、高熵编码或文本混淆的静态检测。
* **防御缓解措施**：对邮件及下载归档内的 `.pdf.wsf` 等文档型双扩展名脚本实施严格隔离拦截，禁止直接执行；在终端行为层重点监控脚本宿主进程（`wscript.exe`）以隐藏窗口方式从用户解压目录派生批处理或命令解释器的行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本档案记录及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/620ef0eb301be1807f330a1772a2543aa814ed6f0320c8cdd70af13ba1205c71/](https://bazaar.abuse.ch/sample/620ef0eb301be1807f330a1772a2543aa814ed6f0320c8cdd70af13ba1205c71/)（来源池：`live_malwarebazaar`）
  * **SHA-256**：`620ef0eb301be1807f330a1772a2543aa814ed6f0320c8cdd70af13ba1205c71`（MD5：`c737c026f34b29ed097c7b6c5913dcb1`；原始归档 ZIP SHA-256：`2bd17d38b03216cf0779896a49e875365d270ba6927bdb753962315b664dc266`，MD5：`ac83b7d623cd58ad36c1ecf74cc49691`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/DoubleExt-WSF-Sibling-Loader_620ef0eb301b_620ef0eb301be1807f330a1772a2543aa814ed6f0320c8cdd70af13ba1205c71.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/DoubleExt-WSF-Sibling-Loader_620ef0eb301be180.wsf`
