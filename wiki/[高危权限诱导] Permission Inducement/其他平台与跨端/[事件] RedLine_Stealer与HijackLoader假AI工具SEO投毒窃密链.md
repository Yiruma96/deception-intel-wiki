# [事件] RedLine Stealer 与 HijackLoader 假 AI 工具 SEO 投毒窃密链

* **攻击类型**：高危权限诱导 / 凭证窃取（Credential Access）与防御规避（Defense Evasion）
* **活跃时间与地区**：2020–2025 · 全球多地（ESET 于 2022-11-30 至 2023-03-23 间追踪到 1,000+ 个独立控制面板 IP，主要分布于俄罗斯、德国、荷兰各约 20% 及芬兰、美国各约 10%；2024 年 10 月 28 日荷兰国家警察、FBI 与 Eurojust 联合发起 Operation Magnus 查封 3 台荷兰服务器与 2 个域名、逮捕 2 人并起诉 1 人，但旧版破解构建体及同源变体仍具残留风险；Zscaler 于 2024 年 3–4 月分析约 50 份内嵌 PNG 的 HijackLoader 样本）
* **涉事软件与样本**：伪装免费 ChatGPT 下载与游戏外挂客户端；恶意家族 `RedLine Stealer`（及其同源克隆体 `META Stealer`）、模块化加载器 `HijackLoader`（又称 `IDAT Loader`，亦投递 Amadey [52.9%]、Lumma Stealer、Raccoon Stealer v2、Remcos RAT、Rhadamanthys）；滥用代码签名证书 `AMCERT,LLC`（Sectigo，已吊销）与疑似被盗证书 `Hangil IT Co., Ltd`（指纹 `28F9A8E7601F5338BF6E194151A718608C0124A8`，已吊销）；已查封后端域名 `fivto[.]online`（RedLine）、`spasshik[.]xyz`（META）及关联 C2 `hxxp://discussiowardder[.]website/api`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流

* **行为序列与强迫交互**：
  1. `RedLine` 运营方以恶意软件即服务（MaaS）模式通过地下论坛与 Telegram 频道出租控制面板（月费 150 美元，终身许可 900 美元），加盟代理（Affiliate）通过构建器自由配置伪装图标与假报错弹窗。
  2. 代理方将 `RedLine Stealer` 及 `HijackLoader` 集成至各类社工投放活动，典型诱饵包括 2023 年伪装成 ChatGPT 免费下载安装包，以及 2024 年上半年伪装成电子游戏外挂工具吸引受害者点击获取。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 2023 年多起投放活动将样本包装为 ChatGPT 的“免费下载”（`"free downloads"`）客户端，2024 年上半年则广泛冒充电子游戏外挂以吸引用户主动下载运行。

#### 阶段 2：诱导下载与伪装执行

* **行为序列与强迫交互**：
  1. 受害者下载并运行伪装图标的恶意安装包或 `HijackLoader` 初始加载器。
  2. 为降低用户警觉，代理方可在构建样本时内置自定义假错误提示（Fake Error Message），在程序启动后弹出伪造报错窗口以解释预期应用为何未能正常运行；部分历史样本附带合法或自签代码签名证书以削弱终端告警。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内隐蔽加载与提权拆盾

* **行为序列与强迫交互**：
  1. 若通过 `HijackLoader` 投递，加载器在联网校验与安全进程排查后，从内嵌或远端拉取的 PNG 图像隐写数据块中解密解压二阶段模块（`ti` / `ti64`），并迁移至用户目录持续驻留。
  2. `HijackLoader` 集成模块化提权与防御规避能力：可借助 `modUAC` / `modUAC64`（通过提权操作或 COM 接口绕过 UAC）与 `WDDATA` 模块静默添加安全软件排除项，随后结合用户态钩子规避及进程镂空（Process Hollowing）将最终窃密载荷注入系统合法子进程（如 `cmd.exe`）内存运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：窃密回传与 MaaS 生态分发

* **行为序列与强迫交互**：
  1. `RedLine Stealer` 启动后先执行地区白名单规避（若系统区域设置为亚美尼亚、阿塞拜疆、白俄罗斯、哈萨克斯坦、吉尔吉斯斯坦、摩尔多瓦、塔吉克斯坦、乌兹别克斯坦、乌克兰或俄罗斯则终止执行）。
  2. 载荷批量采集本地加密货币钱包、浏览器保存的凭据/Cookie/信用卡信息，以及 Steam、Discord、Telegram 与桌面 VPN 客户端数据，按构建标识（Build ID）与机器指纹（HWID）经 WCF（2023 版）或 REST API（2024 版）回传至代理方控制面板，并可通过集成的 Telegram 机器人自动分发或转售日志。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：RedLine MaaS 受害者终端、恶意载荷、代理控制面板与运营方后端模块的整体协作与数据回传架构（ESET Figure 1）](../../assets/report_screenshots/p1_perm/www-eset-com-d6a24705e0_2863225a.png)

---

### 真实样本静态逆向与代码对抗特征

* **RedLine 后端与构建架构（ESET 逆向）**：
  * 全套组件基于 C#/.NET 编写，早期后端拆分为 `RedLine.Nodes.DbController`（以 Protobuf 文件存储代理账户与广告数据）与 `RedLine.Nodes.LoadBalancer`（监听 WCF 服务并经 `VSBuilder` 在服务端动态编译混淆样本）；2024 版合并为单文件 ASP.NET 应用 `Nodes.Api`，同时服务 `RedLine` 与 `META Stealer`，证实两者由同一团队维护。
  * 控制面板采用 `DNGuard` 与 `BoxedApp` 加壳虚拟化并具备调试器检测；样本端由 `Babel Obfuscator`（2023 终身版）转向 `.NET Reactor`（2024 全面启用）混淆，并曾通过 GitHub 死信箱（AES/RSA 加密节点列表）动态解析后端地址，后期改为硬编码 HTTPS 接口。
* **HijackLoader 模块化隐写与反检测机制（Zscaler 逆向）**：
  * 采用多阶段模块化设计，通过动态 API 哈希解析与黑名单安全进程（如 `avgsvc.exe`）延时规避静态与沙箱分析；二阶段载荷经加密压缩后藏匿于 PNG 图像的 `IDAT` 数据块内，内存中按需加载至系统 DLL 代码段执行。
  * 通过在调用敏感系统 API 前后临时加密擦除核心加载模块、结合调用栈伪装与跨模式直接系统调用（Heaven's Gate）绕过安全产品的用户态挂钩监控。
* **防御与检测要点**：终端侧应重点监控非信任安装程序对 PNG 隐写资源的异常内存解密与反射/进程镂空行为，拦截未经授权的 UAC 静默绕过与安全软件排除项修改，并对未知 .NET 可执行文件外连非常规端口或死信箱托管服务的行为实施阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET Research: Life on a Crooked RedLine — Analyzing the Infamous Infostealer's Backend](https://www.eset.com/blog/en/research/life-crooked-redline-analyzing-infamous-infostealers-backend)
  * [Zscaler ThreatLabz: HijackLoader Updates Delivering RedLine & Raccoon](https://www.zscaler.com/jp/blogs/security-research/hijackloader-updates)
