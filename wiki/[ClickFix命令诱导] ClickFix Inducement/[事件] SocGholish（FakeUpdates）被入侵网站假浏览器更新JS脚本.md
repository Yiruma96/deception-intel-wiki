# [事件] SocGholish（FakeUpdates）被入侵网站假浏览器更新JS脚本

* **攻击类型**：被入侵网站驱动式下载（Drive-by Download）与假浏览器更新（FakeUpdates）脚本执行诱导
* **活跃时间与地区**：2018 年起在野活跃（Proofpoint 2022 年 11 月 22 日发布专题报告）· 波兰、意大利、法国、伊朗、西班牙、德国、英国、美国等多国 · 报告发布时 Proofpoint 持续追踪超过 1,000 个活跃恶意植入点，在两周采样窗口内即识别近 300 家受感染网站
* **涉事软件与样本**：
  * **威胁组织/恶意家族**：TA569 / SocGholish（FakeUpdates）
  * **伪装载体**：仿冒浏览器官方更新提示及更新下载弹窗（直接加载于被入侵的合法原站域名下）
  * **载荷文件名示例**：压缩归档内含 JavaScript 脚本（如 `AutoUpdater.js`）
  * **系统执行宿主与侦察手段**：Windows Script Host（`wscript` / `cscript` 等原生脚本宿主）调用 Windows Management Instrumentation（WMI）采集域信任关系、用户名与计算机名
  * **后续投递载荷**：远控木马（RAT）、信息窃取器（Infostealer）、Cobalt Strike，以及针对域控主机环境的勒索软件（WastedLocker、Hive、LockBit，相关后续活动与公开报道的 EvilCorp、Gold Drake、UNC2165 存在重叠）
  * **C2 与分发节点（报告概览图披露）**：Stage 1 被黑原站（Host 1）、Stage 2 假更新托管节点（Host 2）、SocGholish C2 Server、Cobalt Strike Team Server、RAT C2

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：合法网站植入 JS 与非传统渠道流量汇集

* **行为序列与强迫交互**：
  1. 攻击者（TA569）事先入侵合法网站并在网页中植入恶意 JavaScript，重点筛选具备两类流量特征的站点：拥有大规模正规营销或订阅邮件传播的网站，以及 SEO 权重与页面排名极高、会被 Google Alerts 等聚合推送服务自动收录并转发的网站。
  2. 受害者并非直接收到攻击者群发的钓鱼邮件，而是通过正规营销邮件、新闻聚合订阅（如 Google Alerts）或日常浏览点击进入看似完全正常的合法网站链接。
  3. 现代代际的 SocGholish 植入脚本要求访问请求必须来自特定格式的外部引荐来源（单纯直接在地址栏输入 URL 访问往往不会触发）；当页面在浏览器中加载时，注入脚本执行后台第一轮资格校验（检查是否使用 Windows 主机、是否来自外部引荐来源及特定 Cookie 状态），未通过过滤则返回空响应（Null Response），规避安全研究与沙箱分析。

![阶段 1 实景（报告原图）：Proofpoint 披露的 SocGholish 攻击全链路概览图（展示邮件引流、Host 1 注入脚本、多轮资格校验与 Null Response 过滤、Host 2 投递更新及后续 RAT/Cobalt Strike/勒索分支）](../assets/report_screenshots/p4_cf/www-proofpoint-com-a0df7ce61b_6bf1f099.png)

* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（Proofpoint 明确指出 SocGholish 不同于传统钓鱼，无明显行动号召、无紧迫感话术、无威胁或利益承诺，也不直接从攻击者邮箱群发诱饵邮件）。

#### 阶段 2：原站域名下渲染高可信假浏览器更新提示

* **行为序列与强迫交互**：
  1. 当受害者浏览器通过第一轮环境与 Cookie 过滤后，第二阶段控制节点（Host 2）向被入侵的原站（Host 1）返回伪装界面内容。
  2. 网页直接向受害者展示伪装为「浏览器更新」的文件下载提示。由于该更新提示是在用户原本意图访问的合法可信域名上下文中直接加载渲染，极大地增强了更新提示的表面真实性。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 被入侵的合法原站向通过环境校验的 Windows 访客呈现伪装成浏览器更新的下载提示（"presented with the download for a file masquerading as a browser update"），并提示用户下载并执行该更新文件（"prompts the user to download and execute"）。

#### 阶段 3：二次校验后下载压缩包并诱导手动运行 `AutoUpdater.js`

* **行为序列与强迫交互**：
  1. 当用户点击页面上的下载按钮时，服务端会再次执行一轮资格校验（未通过则返回空响应）。
  2. 通过校验的受害者会下载到一个压缩归档文件（`.zip`），解压后内部包含恶意 JavaScript 载荷文件（报告示例文件名为 `AutoUpdater.js`）。
  3. 受害者在本地打开压缩包并双击执行其中的 `.js` 脚本，系统默认由 Windows 原生脚本宿主 `wscript`（或 `cscript`）拉起运行，由此进入第三阶段主机侧入侵。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体提示原话（交互形式为点击下载并双击执行伪装为更新程序的压缩包内脚本）。

#### 阶段 4：WMI 主机画像回传与按环境分级投递远控/勒索软件

* **行为序列与强迫交互**：
  1. 恶意 JS 脚本在 `wscript` 进程下执行后，立即发起一系列 WMI（Windows Management Instrumentation）调用，对本地主机进行环境画像以再次规避分析沙箱。
  2. 脚本采集并向 SocGholish C2 服务器回传的关键信息包括：域信任关系（domain trusts）、当前用户名（username）及计算机名（computer name）。
  3. 经过第三轮主机资格判定后，TA569 依据受害主机所属环境性质快速下发差异化后续载荷（驻留时间极短）：
     * 若目标主机**已加入企业域（domain joined）**：通常快速投放勒索软件（如 WastedLocker、Hive、LockBit）或先投递 Cobalt Strike Team Server 会话；
     * 若目标主机**未加入企业域**：则优先投放远程访问木马（RAT）与信息窃取器（Infostealer），进一步窃取凭据以谋求向企业内网横向移动及后续部署勒索软件的立足点。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（此阶段为脚本宿主后台 WMI 侦察与静默载荷投递，无前端交互）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Part 1: SocGholish, a Very Real Threat From a Very Fake Update - Proofpoint](https://www.proofpoint.com/us/blog/threat-insight/part-1-socgholish-very-real-threat-very-fake-update)
