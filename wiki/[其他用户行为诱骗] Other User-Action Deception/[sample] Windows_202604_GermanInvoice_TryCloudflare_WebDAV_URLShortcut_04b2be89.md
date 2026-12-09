# [sample] Windows 2026-04 德语假发票 TryCloudflare WebDAV 快捷方式实样（双扩展名伪装与临时隧道远程目录挂载 · 04b2be89）

* **攻击类型**：其他用户行为诱骗（德语财务发票双扩展名快捷方式诱导与临时云隧道远程 WebDAV 挂载 · Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-04-28（MalwareBazaar 归档首次捕获） · 面向德语区或涉外财务人员（情报标签：`HUN, url`）；具体感染规模与涉案金额未在原档案披露
* **涉事软件与样本**：原始交付文件名 `Rechnung_2026_04_46220671079901.pdf.url`（Windows InternetShortcut 配置文件，体积 `170` 字节） · 归属分类：`TryCloudflare-WebDAV-URL` · 寄生临时隧道域名与远程共享目录（已去活）：`toolbar-anime-environmental-episodes[.]trycloudflare[.]com/Dokumente` · 样本 SHA-256：`04b2be899ff46dbd58bcd7f843eb3024fc334039940470591384d7d7ce84e475`（原始加密归档 ZIP SHA-256：`27c876c61d776bcefeda7e755cb1a5130f9716c77761505166808f72975f5f65`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/TryCloudflare-WebDAV-URL_04b2be899ff4_04b2be899ff46dbd58bcd7f843eb3024fc334039940470591384d7d7ce84e475.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/TryCloudflare-WebDAV-URL_04b2be899ff46dbd.url`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：德语发票主题双扩展名快捷方式投递

* **行为序列与强迫交互**：
  1. 攻击者以德语发票命名样式 `Rechnung_2026_04_46220671079901.pdf.url` 投递仅 `170` 字节的纯文本快捷方式文件，在默认隐藏已知扩展名的系统中呈现为 PDF 文档。
  2. 该 `.url` 载体不含任何本地可执行二进制或脚本代码，从而绕过传统邮件网关对附件可执行体与宏代码的静态查杀。
* **真实诱骗原话 / 界面文案**：

> **【投递文件名与远程目录诱饵（提取自原档案与本地实样）】**
> * `"Rechnung_2026_04_46220671079901.pdf.url"`（德语：`Rechnung` 意为“发票”，以双扩展名伪装财务 PDF 账单）
> * `"/Dokumente"`（德语：“文档”，远程共享文件夹显示名称）

#### 阶段 2：借系统协议回退机制自动挂载临时隧道远程目录

* **行为序列与强迫交互**：
  1. 受害者双击打开该快捷方式后，Windows 资源管理器解析其中的本地文件访问协议路径，并在域名解析失败时自动回退至 WebClient（WebDAV over HTTPS）服务。
  2. 系统随即连接至攻击者临时创建并可随时销毁的 Cloudflare Quick Tunnel 公共隧道域名，将远端 `/Dokumente` 目录直接挂载到本机资源管理器视图中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：远程共享文件夹内诱骗二次双击恶意载荷

* **行为序列与强迫交互**：
  1. 攻击者在挂载出的远程 `/Dokumente` 目录下托管伪装为发票文档的二阶段恶意文件（如 `.lnk`、`.msi` 或可执行体），引导未察觉异常的受害者继续双击运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：远程载荷触发与边界说明

* **行为序列与强迫交互**：
  1. 二阶段文件在远端 WebDAV 共享路径被触发后进一步加载执行远控或窃密程序。
  2. 静态分析边界说明：本地实样仅包含 `170` 字节 `.url` 入口配置，不含任何自定义密码输入界面或发票正文文本；实际托管在临时隧道 `/Dokumente` 下的二阶段载荷位于外部服务器，未内置于当前样本内。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **零代码快捷方式寄生云隧道架构原理（提取自本地实样 `04b2be89...url`）**：
  * **核心架构（Initial Access / Execution / Defense Evasion）**：样本完全剥离本地恶意代码与脚本，仅利用标准 `[InternetShortcut]` 配置将目标指向 `trycloudflare[.]com` 临时隧道；依托 Windows 资源管理器对远程路径自动回退 WebDAV 挂载的系统机制，结合 `.pdf.url` 双扩展名伪装，在绕过邮件安全网关静态扫描的同时，将真实恶意载荷保留在一次性云隧道服务器端。
* **防御缓解措施**：
  * 在邮件网关与终端侧严格拦截或隔离外部传入的 `.url` InternetShortcut 附件；在企业环境中禁用非必需的 `WebClient` 服务，或对指向公有临时隧道域名的远程 WebDAV 挂载与跨共享目录执行行为实施阻断与告警。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`04b2be899ff46dbd58bcd7f843eb3024fc334039940470591384d7d7ce84e475`）：[https://bazaar.abuse.ch/sample/04b2be899ff46dbd58bcd7f843eb3024fc334039940470591384d7d7ce84e475/](https://bazaar.abuse.ch/sample/04b2be899ff46dbd58bcd7f843eb3024fc334039940470591384d7d7ce84e475/)
  * 样本与归档校验：解包实样 SHA-256 `04b2be899ff46dbd58bcd7f843eb3024fc334039940470591384d7d7ce84e475`（`170` 字节）；原始加密归档 ZIP SHA-256 `27c876c61d776bcefeda7e755cb1a5130f9716c77761505166808f72975f5f65`（`423` 字节）
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/TryCloudflare-WebDAV-URL_04b2be899ff4_04b2be899ff46dbd58bcd7f843eb3024fc334039940470591384d7d7ce84e475.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/TryCloudflare-WebDAV-URL_04b2be899ff46dbd.url`
  * 本地历史归档路径：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\04b2be899ff46dbd\04b2be899ff46dbd58bcd7f843eb3024fc334039940470591384d7d7ce84e475.url`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\04b2be899ff46dbd\04b2be899ff46dbd58bcd7f843eb3024fc334039940470591384d7d7ce84e475.zip`
