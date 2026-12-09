# [sample] 布鲁塞尔伊朗核危机闭门会议 HTML 滥用 search 协议重定向 SMB 实样（APT-SearchURISMB）

* **攻击类型**：APT 定向鱼叉投递 · 滥用 Windows `search:` URI 协议重定向远程 SMB 共享的 HTML 诱饵
* **活跃时间与地区**：原归档记录标注 `2026-11-05`（来源 `live_malwarebazaar`；注：单包字节内未含独立捕获时间字段） · 围绕布鲁塞尔外交与国际关系智库议程的定向投递（含个性化目标标识 `i.raczynski_2`） · 原档案未披露发案总量、感染量与涉案金额
* **涉事软件与样本**：诱饵载体 `Meeting_Program_Iran_Brussels_14.11.2026.html`（`5,575` 字节，页面标题 `"Meeting Program: Iran Nuclear Crisis Scenarios 2027 | Brussels, 14 Nov 2026"`） · 远程 SMB 服务器 `38[.]244[.]132[.]48`（共享路径 `\\38[.]244[.]132[.]48\iran_scenarios\i.raczynski_2\`，伪装显示名 `Iran Crisis`） · 归属家族 `APT-SearchURISMB` · 平台 `Windows` · SHA-256：`ec6ee066bbefbedfad45706f26e5f121e56ae696a0af6d25cc3f94ae7f48c07c` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT-SearchURISMB_ec6ee066bbef_ec6ee066bbefbedfad45706f26e5f121e56ae696a0af6d25cc3f94ae7f48c07c.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/APT-SearchURISMB_ec6ee066bbefbedf.html`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高仿真外交闭门会议议程 HTML 投递

* **行为序列与强迫交互**：
  1. 攻击者以位于布鲁塞尔的欧洲国际关系研究所闭门会议日程为主题构造离线 HTML 文件（`5,575` 字节），面向外交与研究目标进行定向投递。
  2. 受害者在本地浏览器中打开 HTML 文件后，首先呈现会议机构地址与伊朗核危机推演议程正文以建立信任（注：原档案提及针对浏览器的环境过滤逻辑与提示块隐藏行为未在实测摘录片段中直接呈现）。
* **真实诱骗原话 / 界面文案**：

> **【HTML 页面标题与伪造会议议程文案（实测样本原文）】**
> * `"Meeting Program: Iran Nuclear Crisis Scenarios 2027 | Brussels, 14 Nov 2026"`（会议议程：2027 年伊朗核危机情景 | 布鲁塞尔，2026 年 11 月 14 日）
> * `"European Institute of International Relations, 27 A Boulevard Charlemagne, Brussels"`（欧洲国际关系研究所，布鲁塞尔查理曼大道 27A 号）
> * `"Iran Nuclear Crisis: Development Scenarios Through the End of 2027"`（伊朗核危机：截至 2027 年底的事态推演情景）

#### 阶段 2：页尾脚本延迟注入协议元刷新跳转

* **行为序列与强迫交互**：
  1. 页面加载后，页尾脚本在延迟后向文档动态写入 `<meta http-equiv="refresh">` 跳转指令，无需受害者点击页面内超链接即可自动触发导航。
  2. 跳转目标并非常规 HTTP/HTTPS 网址，而是 Windows 特有的 `search:` 协议 URI。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：触发资源管理器连接公网 SMB 共享与标识伪装

* **行为序列与强迫交互**：
  1. Windows 系统响应 `search:` 协议调用，将资源管理器导向携带 `crumb=location:` 参数的公网 SMB UNC 路径 `\\38[.]244[.]132[.]48\iran_scenarios\i.raczynski_2\`，其中包含面向特定目标的子目录标识 `i.raczynski_2`。
  2. URI 通过 `displayname=Iran%20Crisis` 参数在资源管理器界面中掩盖真实公网 IP 与共享路径，既可在连接阶段被动收集目标主机的 NTLM 认证流量，也可在远程共享窗口内继续诱导用户点击恶意文件。
* **真实诱骗原话 / 界面文案**：

> **【Windows 资源管理器伪装显示名（`displayname` 参数）】**
> * `"Iran Crisis"`（伊朗危机）

---

### 真实样本静态逆向与代码对抗特征

* **HTML 载体结构特征（实样 `ec6ee066...html`，`5,575` 字节）**：
  * 全文不包含 HTTP/HTTPS 外链与密码输入表单（`has_pwd_input=false`），不属于传统网页凭据钓鱼，而是面向 Windows 协议处理程序的重定向诱饵。
* **协议滥用与地址伪装手法**：
  * **延迟 `meta refresh` 注入**：利用页面加载后的动态脚本触发 `search:` URI 跳转，降低静态分析直接提取重定向目标的概率。
  * **`search:` 参数组合伪装**：通过 `query=`、`crumb=location:\\38[.]244[.]132[.]48\iran_scenarios\i[.]raczynski_2\` 与 `displayname=Iran%20Crisis` 组合，将外部公网 SMB 共享以会议主题名称呈现于本地资源管理器。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇由原样本归档记录及本地实样静态核验整理，关联父级事件档案 `wiki/[APT攻击] APT Campaigns/[APT] 外交与军政主题HTML滥用search协议重定向远程SMB共享窃密与诱点执行链.md`）
* **真实下载样本**：
  * 来源池：`live_malwarebazaar` · SHA-256：`ec6ee066bbefbedfad45706f26e5f121e56ae696a0af6d25cc3f94ae7f48c07c`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT-SearchURISMB_ec6ee066bbef_ec6ee066bbefbedfad45706f26e5f121e56ae696a0af6d25cc3f94ae7f48c07c.zip`
  * 本地样本总库解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/APT-SearchURISMB_ec6ee066bbefbedf.html`
