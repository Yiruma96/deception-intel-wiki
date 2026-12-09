# [事件] Rhadamanthys Stealer 集成AI OCR自动识别图片助记词与2025捣毁案

* **攻击类型**：MaaS 模块化信息窃密木马（Infostealer）· ClickFix 剪贴板命令诱导、网页脚本注入与端侧 AI OCR 助记词提取
* **活跃时间与地区**：2022 年首次发现 – 2025 年 11 月 13 日（Operation Endgame 国际执法行动捣毁） · 北美、南美及全球范围（因允许攻击俄罗斯及独联体目标而被部分地下论坛封禁）；2025 年观测活动量显著上升，至 2025 年 11 月 13 日执法机构在 Operation Endgame 中捣毁 Rhadamanthys 管理节点、附属服务器及关联代理服务 Elysium Proxy Bot（此前系列行动已使受打击家族在邮件恶意投递中的占比从 2023 年 3 月的 17% 降至 2025 年 9 月的 1%）
* **涉事软件与样本**：恶意家族为 Rhadamanthys Stealer（含集成 AI OCR 的 v0.7.0 及强化混淆的 v0.9.X），开发者代号 `kingcrete2022`（月租约 $250–$500，配套 Elysium Proxy Bot 与加密混淆服务）；关联投递团伙包括 TA571、TA866、TA2541、TA547、TA585 与 Aggah 等；常经 SystemBC、DarkGate、GuLoader、CastleLoader、DOILoader 等加载，或与 Remcos、zgRAT、Lumma 协同投递；典型伪装域名包括 `appeal[.]strike-submit[.]com`、`support-review[.]org`、`policy[.]video` 与被入侵注码站点 `tdsworkout[.]com`；代表性样本与载荷 SHA-256 包括 `shielders.msi`（`13f0bf908679bea560806fd3c14ef581b3cadbab2ff07a6adf04d97995924707`）、`DpiChrysler.exe`（`b0c9d619256fdf220fbb39945fac5a040b5e836f1eae0459b4fcbf2b451420a7`）及 ClickFix 关联载荷（`ff14b28408121ebe4a5d0c2f14b9dc99e987e89b56392dc214481197d4815456`、`c9026ffc02f11204ac1eb1183376a5cee74f7897d948bdcd59c06f31de2671fa`）；代表性 C2 网关包括 `84[.]200[.]80[.]8`、`85[.]192[.]61[.]140`、`193[.]221[.]200[.]93`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（被黑网站注入、物流仿冒与假版权申诉邮件）

* **行为序列与强迫交互**：
  1. **被入侵网站注入链（2025 年 10 月）**：攻击者向受害站点（如 `tdsworkout[.]com`）注入恶意脚本，引导访客加载攻击者托管基础设施上的仿冒 Cloudflare Turnstile 人机验证界面。
  2. **物流主题邮件链（2025 年 10 月）**：针对地面运输与物流行业发送钓鱼邮件，内含链接跳转至仿冒物流公司的页面，诱导收件人签署表单并点击确认后跳转至下一阶段诱导页。
  3. **假 YouTube DMCA 申诉链（2025 年 8–9 月）**：针对娱乐与媒体机构发送内含 PDF 的邮件，点击 PDF 链接跳转至借助 Lovable App 搭建的仿冒“Youtube DMCA”版权申诉页面；页面要求用户输入 YouTube 频道 URL 并实时抓取公开元数据，借此声称该频道面临侵权风险、必须提交申诉。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 仿冒物流确认页面指示收件人签署表单并点击「submit」（提交）完成核验；仿冒 YouTube 版权申诉页面在读取用户提交的频道实时元数据后，声称目标频道需要发起申诉（appeal）。
>
> **【界面关键词】**
> * `"submit"`（提交）、`"Youtube DMCA"`（YouTube 版权申诉主题）

#### 阶段 2：诱导执行（ClickFix 剪贴板命令诱导与 MSI 伪装）

* **行为序列与强迫交互**：
  1. 在仿冒 Cloudflare 验证页通过后，页面控制浏览器切换至全屏并渲染虚假安全更新提示，与物流、YouTube 申诉诱饵页一并采用 **ClickFix** 社会工程技术。
  2. 诱导页引导受害者点击按钮或手动复制预设指令，粘贴至 Windows“运行”对话框（Run box）或系统终端执行，从而绕过浏览器下载拦截，由受害者亲手触发恶意 PowerShell 或 HTA 载荷下载。
  3. 在其余投递分支中，攻击者亦借助恶意广告（Google Ads）或邮件附件直接投放伪装为常规软件安装包的 MSI 文件（如 `shielders.msi`），降低传统安全策略的警惕度。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 虚假安全更新与 ClickFix 引导界面明确要求受害者复制指定指令，将其粘贴到 Windows 运行框中执行以完成“验证”或“申诉”。

#### 阶段 3：隐蔽加载与端侧 AI OCR 扫图窃密

* **行为序列与强迫交互**：
  1. 载荷执行后采用多阶段无文件及延迟机制对抗分析：例如 YouTube 主题链路触发的 HTA 通过 COM 接口在内存中静默构建含宏工作簿并注入执行下一阶段载荷；v0.7.0 支持 MSI 延迟重执行，v0.9.X 系列则重新引入 PNG 隐写术隐藏载荷并强化浏览器/设备指纹收集。
  2. 进入信息采集阶段后，Rhadamanthys 在端侧调用集成的 AI 光学字符识别（OCR）引擎，自动扫描本地截屏与图片文件中的加密货币钱包助记词，并同步收割浏览器凭据、会话 Cookie、金融信息及系统配置数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：加密外传与 Operation Endgame 捣毁

* **行为序列与强迫交互**：
  1. 端侧识别出的钱包助记词文本及各类凭证被加密外传至 C2 网关（如 `/gateway/` 路径）供攻击者接管资金与账号。
  2. 2025 年 11 月 13 日，全球执法机构与安全研究团队在 **Operation Endgame** 行动中接管并摧毁 Rhadamanthys 核心管理节点、部分附属基础设施及 Elysium Proxy Bot，同时披露运营方涉嫌反窃附属成员数据的证据，有效削弱了该黑产服务生态的运作能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **端侧防御与检测特征**：
  * **行为对抗机制**：v0.7.0 起采用合法 MSI 封装、执行延迟重启动及基于 PNG 隐写与内存注入的多阶段加载策略以规避常规静态查杀；v0.7.0 首次将 AI OCR 模型直接集成于窃密客户端侧，用于在本地离线识别图像中的助记词。
  * **检测与阻断锚点**：Recorded Future（Insikt Group）提出了针对特定互斥体（Mutex）的终端“疫苗/熔断开关”防御思路，可阻止样本执行窃密模块；Proofpoint 与 Emerging Threats 亦针对其 DNS 查询、TLS SNI、恶意 SSL 证书指纹及数据外传流量构建了网络侧检测规则。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Rhadamanthys Stealer Adds Innovative AI Feature in Version 0.7.0 - Recorded Future](https://www.recordedfuture.com/research/rhadamanthys-stealer-adds-innovative-ai-feature-version)
  * [Operation Endgame Quakes Rhadamanthys - Proofpoint](https://www.proofpoint.com/us/blog/threat-insight/operation-endgame-quakes-rhadamanthys)
