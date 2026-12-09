# [sample] APT 2026-06 朝鲜 Kimsuky 组织审稿诱饵 Review.chm（15.6 KB 精简 ITSF 帮助文件定向钓鱼实样）

* **攻击类型**：APT 鱼叉式钓鱼（Spearphishing）· 学术审稿主题编译帮助文件（`.chm`）定向诱饵投递
* **活跃时间与地区**：2026-06-22 首次捕获 · 关联朝鲜 Kimsuky（Emerald Sleet / Velvet Chollima）针对智库学者、记者及政策研究员的定向窃密行动（原文未披露具体受害人数量或地域分布统计）
* **涉事软件与样本**：原始样本 `Review.chm`（`15,686` B，家族归类 `Kimsuky-CHM-Spearphish`，情报标签 `apt, chm, DPRK, Kimsuky`）；同源 15–16 KB CHM 兵器库对照样本包括 `BN_FIU_2026.chm`（`15,888` B）与 `Condor_API-1.chm`（`16,311` B）；利用 Windows 系统帮助查看器 `hh.exe` 解析执行；SHA-256 为 `0efbd18c77479b458078521c18bdad84852b71250122a17cb8105c10d3df38d4`；本地样本总库路径为 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky-CHM-Spearphish_0efbd18c7747_0efbd18c77479b458078521c18bdad84852b71250122a17cb8105c10d3df38d4.zip` 与 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky-CHM-Spearphish_0efbd18c77479b45.chm`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充期刊 / 智库编辑发送“稿件评审意见”鱼叉邮件

* **行为序列与强迫交互**：
  1. 攻击者沿用 Kimsuky 针对智库学者、记者与政策研究员的典型剧本，以“学术期刊或智库稿件评审意见”为名义发送携带 `Review.chm`（`15,686` 字节）的压缩包或附件邮件。
  2. 借助审稿反馈这一高频业务场景以及默认禁用 Office 宏环境下的格式切换（以 `.chm` 替代传统带宏文档），诱导收件人查看所谓评审意见（原档案未披露具体邮件发件人及全文）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导双击经 `hh.exe` 打开帮助容器

* **行为序列与强迫交互**：
  1. 受害学者双击打开 `Review.chm` 后，Windows 系统自动调用受信任的 `hh.exe` 解析 `ITSF` 容器并加载内嵌页面条目 `/page_1.html`。
  2. 容器目录元数据中还存在 `/wallet.hhc` 与 `/wallet.hhk` 两个内部条目名（与同期 `BN_FIU_2026.chm` 的内部目录命名模式一致）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：内嵌对象静默触发与二阶段窃密（基于同类行动推断边界）

* **行为序列与强迫交互**：
  1. 按照原档案对 Kimsuky 审稿 CHM 战术链路的描述，`/page_1.html` 旨在通过隐藏的 ActiveX `Shortcut` 控件静默调用 PowerShell 或 VBS 建立持久化并窃取研究稿件与邮箱凭据。
  2. 需明确静态实证边界：由于样本内部正文经 `LZX` 压缩封装，静态字节层面仅可证实 `15,686` 字节 `ITSF` 头及 `/page_1.html`、`/wallet.hhc`、`/wallet.hhk` 内部条目名，未直接检出明文命令行、ActiveX 定义或 C2 地址，实际载荷与触发指令需通过解压或运行期行为观测验证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **载体格式与容器魔数**：Windows Compiled HTML Help（`.chm`），文件大小 `15,686` 字节，文件头为标准 `ITSF` 魔数 `0x4954534603000000`。
* **轻量级标准化打包指纹**：相较于部分南亚组织数百 KB 的文档型 CHM，本样本极其精简（仅 `15.6 KB`），与金融主题 `BN_FIU_2026.chm`（`15,888` 字节）及技术接口主题 `Condor_API-1.chm`（`16,311` 字节）高度收敛，表明同一时期存在高度模板化的轻量化 CHM 生成器。
* **静态提取边界与内部条目**：文件整体 `printable_ratio` 为 `0.162`，原始文本扫描仅提取出 37 条可读字符串；容器结构可确认内含 `/page_1.html` 及 `/wallet.hhc`、`/wallet.hhk` 内部条目名，正文载荷因 `LZX` 压缩而在未解包状态下不可读，静态未提取到任何明文回连地址或执行命令。
* **关联父事件档案**：`wiki/[APT攻击] APT Campaigns/[APT] Kimsuky假冒Daily NK韩文媒体邮件诱开CHM触发Shortcut窃密.md`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原文未附外部网页报告链接（本档案为单包样本静态实证记录，关联父事件见同目录 `[APT] Kimsuky假冒Daily NK韩文媒体邮件诱开CHM触发Shortcut窃密.md`）。
* **真实下载样本**：
  * MalwareBazaar 样本归档：[MalwareBazaar（SHA-256：0efbd18c）](https://bazaar.abuse.ch/sample/0efbd18c77479b458078521c18bdad84852b71250122a17cb8105c10d3df38d4/)
  * 完整 SHA-256：`0efbd18c77479b458078521c18bdad84852b71250122a17cb8105c10d3df38d4`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky-CHM-Spearphish_0efbd18c7747_0efbd18c77479b458078521c18bdad84852b71250122a17cb8105c10d3df38d4.zip`
  * 本地样本总库解包载荷：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky-CHM-Spearphish_0efbd18c77479b45.chm`
