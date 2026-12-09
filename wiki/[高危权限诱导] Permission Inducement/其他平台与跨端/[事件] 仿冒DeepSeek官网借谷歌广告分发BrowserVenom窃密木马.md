# [事件] 仿冒DeepSeek官网借谷歌广告分发BrowserVenom窃密木马

* **攻击类型**：高危权限诱导 / 搜索引擎恶意广告与社交劫持引流 / 假冒 AI 离线客户端安装包及管理员提权诱导
* **活跃时间与地区**：2025 年 3 月至 2025 年 6 月 · 全球多国（Kaspersky 已在巴西、古巴、墨西哥、印度、尼泊尔、南非与埃及检测到多起 BrowserVenom 感染；同期在 X 平台借被劫持账号推广的假 DeepSeek 贴文单条获 120 万次浏览及超 100 次疑似僵尸号转发）
* **涉事软件与样本**：伪装应用为不存在的 DeepSeek / Grok Windows 原生客户端及 DeepSeek-R1 离线部署工具（捆绑正版 `Ollama` 或 `LM Studio` 安装选项）；钓鱼域名包括 `deepseek-ai-soft[.]com`、`deepseek-pc-ai[.]com`、`v3-deepseek[.]com`、`v3-grok[.]com`；关联恶意广告主账户示例含希伯来语名称 `תמיר כץ` 及遭劫持的澳洲初创公司 X 蓝标账号 `Lumina Vista`；恶意载荷涵盖 MSIL 窃密木马（Malwarebytes 检出名 `Malware.AI.1323738514`）、Windows SSH 后门植入脚本及浏览器代理劫持木马 `BrowserVenom`；核心依赖权限为 Windows 管理员权限（用于绕过防护并修改全系统浏览器代理或启用 SSH 服务）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：谷歌赞助广告投毒与劫持蓝标社媒引流

* **行为序列与强迫交互**：
  1. 攻击者趁 DeepSeek-R1 与 Grok-3 走红，一方面在 Google 搜索投放恶意赞助广告（当用户搜索 `"deepseek r1"` 或 DeepSeek 相关关键词时排在自然结果之前，广告主实为无关第三方账户如希伯来语主体 `תמיר כץ`）；另一方面利用疑似被盗的澳洲初创企业 `Lumina Vista` 蓝标 X 账号付费推广并配合机器人账号转发（浏览量达 120 万），将潜在受害者导向高仿官方网站。
  2. 部分仿冒站点（如 `deepseek-pc-ai[.]com`、`deepseek-ai-soft[.]com`）内置 IP 地理围栏过滤，对俄罗斯等特定地区访问者仅返回由大模型生成的无害说明占位页，对其他地区访问者则展示恶意下载落地页；BrowserVenom 落地页还会校验客户端操作系统，仅向 Windows 访问者展示离线部署下载入口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段搜索广告或社媒贴文的完整逐字文案。

#### 阶段 2：高仿官网下载页与人机验证筛选

* **行为序列与强迫交互**：
  1. 受害者进入仿冒站点后，页面高度复刻 DeepSeek 官网视觉与蓝鲸标志，突出展示醒目的蓝色 `Download` 按钮以及 `Start Now`、`Free Open License` 引导卡片，利用用户对“免费本地桌面端”的期待促使其点击下载（无论点击 `Download` 还是 `Start Now` 均会触发恶意安装程序下载）。
  2. 在 BrowserVenom 变种链路中，用户点击离线工具下载按钮后，页面还强制要求先通过一道 CAPTCHA 人机验证测试以过滤自动化安全爬虫，随后下发恶意安装程序。
* **真实诱骗原话 / 界面文案**：

> **【高仿 DeepSeek 下载页主视觉与按钮文案（取自 Malwarebytes 实景截图）】**
> * `"DeepSeek-R1 is now live and open source, rivaling OpenAI's Model o1. Available on web, app, and API. Click for details."`（DeepSeek-R1 现已上线并开源，媲美 OpenAI Model o1。支持网页、应用与 API，点击查看详情。）
> * `"Into the unknown"`（探索未知）
> * `"Download"`（下载）
> * `"Start Now — Better then chatGPT. Experience the intelligent model."`（立即开始——比 ChatGPT 更出色，体验智能模型。）
> * `"Free Open License — Chat on the go with DeepSeek-V3. Your free all-in-one AI tool"`（免费开源许可——随时随地与 DeepSeek-V3 对话，你的免费全能 AI 工具。）

![阶段 2 实景（报告原图）：仿冒 DeepSeek 官网下载落地页（deepseek-ai-soft.com），通过醒目 Download 与 Start Now 按钮诱导下载恶意客户端](../../assets/report_screenshots/p1_perm/www-malwarebytes-com-fc0c20123c_99ba3798.png)

#### 阶段 3：合法离线工具捆绑掩护与 Windows 管理员权限诱导

* **行为序列与强迫交互**：
  1. 运行 BrowserVenom 假安装程序后，向导界面向受害者提供下载并安装合法开源离线模型工具 `Ollama` 或 `LM Studio` 的选项，借真实工具安装进度消除受害者戒心。
  2. 该安装流程强依赖 Windows 管理员权限：只有在具备管理员权限的用户配置下执行并放行提权后，后台恶意组件才会绕过 Windows Defender 保护完成部署；若当前账户无管理员权限，感染过程将中止。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段安装向导的具体逐字文案。

#### 阶段 4：全浏览器代理劫持、SSH 后门开启与凭据收割

* **行为序列与强迫交互**：
  1. 在 BrowserVenom 分支中，木马部署完成后强制改写系统内全部主流浏览器配置，将用户网页流量定向经由攻击者控制的恶意代理服务器转发，进而持续监控浏览行为并窃取账号凭据及敏感数据。
  2. 在 MSIL 木马与社媒引流分支中，恶意安装包运行后并不提供任何可用客户端，而是静默访问恶意地址并利用脚本启用 Windows SSH 服务、写入攻击者公钥以建立持久化远程接管通道，同时执行窃密载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **环境定向与流量过滤对抗**：恶意落地基础设施综合运用 IP 地理围栏、操作系统指纹校验（仅定向 Windows 终端）及下载前 CAPTCHA 挑战，降低安全研究节点与自动化爬虫捕获真实载荷的概率。
* **合法开源工具捆绑与防御规避**：BrowserVenom 安装器将恶意植入过程隐藏于正版 `Ollama` / `LM Studio` 的安装选项背后，在获取 Windows 管理员权限后执行特定的 Windows Defender 规避逻辑，再实施全系统浏览器代理劫持。
* **端侧检测与防御聚焦点**：此类攻击本质上利用「热门 AI 工具缺乏官方桌面端的信息差」叠加搜索引擎广告位信任，防御应重点核查非官方域名下载的未签名安装包、非预期提权修改系统级浏览器代理策略及异常启用本地 SSH 服务的行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [DeepSeek users targeted with fake sponsored Google ads that deliver malware - Malwarebytes](https://www.malwarebytes.com/blog/news/2025/03/deepseek-users-targeted-with-fake-sponsored-google-ads-that-deliver-malware)
  * [New malware posing as an AI assistant steals user data - Kaspersky](https://me-en.kaspersky.com/about/press-releases/new-malware-posing-as-an-ai-assistant-steals-user-data)
  * [Attackers distributing Trojans disguised as DeepSeek or Grok clients for Windows - Kaspersky](https://www.kaspersky.com/blog/trojans-disguised-as-deepseek-grok-clients/53116)
