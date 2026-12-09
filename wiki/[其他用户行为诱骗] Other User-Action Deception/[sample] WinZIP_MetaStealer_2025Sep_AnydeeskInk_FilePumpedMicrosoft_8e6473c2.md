# [sample] WinZIP_MetaStealer_2025Sep_AnydeeskInk_FilePumpedMicrosoft_8e6473c2（2025-09-12 MetaStealer 仿冒远控域投递与 740 MB 体积膨胀微软压缩包实样）

* **攻击类型**：初始访问 / 防御规避 · 仿冒远程协作软件拼写域名引流、微软品牌错配命名与高压缩比体积膨胀文件投递
* **活跃时间与地区**：2025-09-12 首次捕获（MalwareBazaar 归档） · 面向 Windows 桌面端用户；原档案未披露具体受害地区、感染规模与涉案金额
* **涉事软件与样本**：
  * **诱饵载体与 ZIP 内部成员**：归档原始交付名 `microsoft.zip`（实测 `5,458,624` 字节，ZIP 魔数 `504b0304`）；中央目录唯一成员 `microsoft.exe`（未压缩 `740,053,792` 字节 / 约 `705.8 MiB`，压缩后 `5,458,428` 字节，压缩比约 `135.6:1`）
  * **恶意家族与情报标签**：`MetaStealer`（MalwareBazaar 情报标签：`anydeesk-ink, file-pumped, MetaStealer, zip`）
  * **仿冒域名与静态边界**：情报归档关联双字母拼写仿冒域 `anydeesk[.]ink`（仿冒 AnyDesk）；本地 ZIP 容器内部无内嵌域名、代码签名或假密码框 UI
  * **SHA-256**：`8e6473c26b957b17e1510152359218990d00dfeaa166488df384e790078b6448`（加密归档包 SHA-256：`a518206153ad691abc3bf667f2fe9790675e2c8bca869bdc65a0abdce8bfec2a`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MetaStealer_8e6473c26b95_8e6473c26b957b17e1510152359218990d00dfeaa166488df384e790078b6448.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MetaStealer_8e6473c26b957b17.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒远控品牌域名引流与微软命名压缩包投递

* **行为序列与强迫交互**：
  1. 依据 MalwareBazaar 情报标签，攻击者借用重复字母拼写仿冒域名 `anydeesk[.]ink`（仿冒远程协作工具 AnyDesk）吸引需下载远控工具的目标用户。
  2. 实际向受害者交付名为 `microsoft.zip` 的压缩包（内含单一成员 `microsoft.exe`），借微软受信任系统组件名义进一步降低打开戒心。
* **真实诱骗原话 / 界面文案**：

> **【仿冒品牌域与交付载体标识（情报归档与 ZIP 实测）】**
> * 仿冒下载域：`anydeesk[.]ink`（原文未披露落地网页具体文案）；交付压缩包名：`"microsoft.zip"`；内嵌可执行文件名：`"microsoft.exe"`

#### 阶段 2：`740 MB` 文件膨胀规避杀软体积限制

* **行为序列与强迫交互**：
  1. 压缩包传输体积仅为 `5.46 MB`（成员压缩态 `5,458,428` 字节），解压至磁盘时 `microsoft.exe` 瞬间膨胀至 `740,053,792` 字节（约 `705.8 MiB`）。
  2. 通过高压缩比冗余填充（File Pumping）使内层可执行文件突破多数终端查杀与云沙箱的单文件扫描大小上限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：可执行体运行与静态边界说明

* **行为序列与强迫交互**：
  1. 目标运行解压后的 `microsoft.exe` 后，依据 MalwareBazaar 情报归属执行 `MetaStealer` 凭据窃密，收集浏览器、邮件客户端与加密钱包数据。
  2. 静态分析边界说明：本地取证已通过 ZIP 中央目录头确证 `microsoft.exe` 存在 `135.6:1` 极端体积膨胀；内层 `705.8 MiB` PE 文件未落盘展开，其家族归属与外联域名依赖外部情报标签，外层容器内不含登录表单或密码框界面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **ZIP 中央目录头膨胀实测数据**：
```text
外层容器: 标准 ZIP (Magic = 504b0304), 全重 5,458,624 bytes
唯一成员: microsoft.exe
  - 未压缩体积 (file_size): 740,053,792 bytes (约 705.8 MiB)
  - 压缩后体积 (compress_size): 5,458,428 bytes (约 5.21 MiB)
  - 压缩比: ~135.6 : 1
```
* **架构原理与防御缓解措施**：
  * **架构原理**：利用高重复冗余填充在不显著增加网络下载体积的前提下将 PE 载荷膨胀至数百兆字节，绕过扫描器体积上限，并叠加拼写仿冒域与知名厂商文件命名实现社工掩护。
  * **防御缓解措施**：无需完整解压落盘，仅在网关与终端侧解析 ZIP 中央目录头，对“未压缩体积巨大且压缩比异常畸高的单一可执行成员”直接拦截或剥离尾部膨胀数据后送检；同时针对头部远控软件的仿冒域名实施 DNS 与 URL 拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案依据原样本归档记录及本地落盘 ZIP 实样静态核验整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`8e6473c26b957b17e1510152359218990d00dfeaa166488df384e790078b6448`）：[https://bazaar.abuse.ch/sample/8e6473c26b957b17e1510152359218990d00dfeaa166488df384e790078b6448/](https://bazaar.abuse.ch/sample/8e6473c26b957b17e1510152359218990d00dfeaa166488df384e790078b6448/)
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MetaStealer_8e6473c26b95_8e6473c26b957b17e1510152359218990d00dfeaa166488df384e790078b6448.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MetaStealer_8e6473c26b957b17.zip`
