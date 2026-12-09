# [事件] 仿冒 Midjourney 与 Sora 桌面下载页借社媒广告投放窃密木马

* **攻击类型**：恶意广告引流（Malvertising） / 仿冒软件投毒与浏览器扩展窃密
* **活跃时间与地区**：2023 年 6 月起持续活跃至 2024 年 4 月（主仿冒 Midjourney 专页于 2023 年 6 月 28 日被劫持、2024 年 3 月 8 日关停，随后攻击者于 3 月 8–9 日及 3 月 18 日快速重建多页）· 全球，重点投放德国、波兰、意大利、法国、比利时、西班牙、荷兰、罗马尼亚、瑞典等欧洲国家 · 单一仿冒 Midjourney 专页粉丝达 120 万，面向 25–55 岁男性用户的欧洲广告触达约 50 万人；关停后新接管专页截至 2024 年 3 月 26 日已聚集 63.7 万粉丝。
* **涉事软件与样本**：仿冒品牌涵盖 Midjourney、OpenAI Sora AI、DALL-E 3、ChatGPT 4.5/5、Google Gemini AI、Evoto、CapCut / CapCut Pro、Photo Effects Pro 及数字营销课程文档；投递四大恶意软件即服务（MaaS）家族——Rilide Stealer V4（伪装 Google Translate 浏览器扩展，载体含 `OpenAI Sora official version setup.msi` 等）、Vidar Stealer（`Midjourney.7z` / `g2m.dll`）、IceRAT（JPHP 编写，`Midjourneyv6.exe` 等）及 Nova Stealer（作者 Sordeal，伪装 `.pdf.exe` / `.xlsx.exe` 双后缀文件）；仿冒域名集群逾 25 个（如 `aimidjourney[.]agency`、`getmidjourney[.]tech`、`mid-journey[.]pro` 等），并借助 Dropbox、Google Drive 与 GoFile 托管恶意包。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：账号接管与精准社媒恶意广告引流

* **行为序列与强迫交互**：
  1. **劫持高粉专页改头换面**：攻击者接管既有 Facebook 账号后，替换专页名称、头像、封面与简介，伪装为 Midjourney、Sora AI 等热门生成式 AI 官方账号（部分被盗专页的原号主曾在评论区留言警示账号遭黑客入侵）。
  2. **定向赞助广告投放**：攻击者持续发布高互动 AI 图像视频、版本升级说明、针对法/德/西等国定制的本地化素材以及 NFT 艺术品铸造变现文案，借助 Meta 赞助广告系统精准触达内容创作者与中青年男性群体。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（仿冒 AI 官方专页与赞助广告诱饵）】**
> * 恶意 Facebook 专页与赞助广告配合 AI 生成视频与图片，宣称提供热门生成式 AI 工具的「官方桌面版」与功能增强更新，以免费访问、抢先试用及创作并铸造 NFT 艺术品变现为卖点，诱导用户点击链接下载客户端。

#### 阶段 2：跳转仿冒下载站与投递伪装安装包

* **行为序列与强迫交互**：
  1. **直链网盘与高仿官网双轨分发**：部分广告直接导向 Dropbox 或 Google Drive 下载链接；Midjourney 专项战役则搭建十余个高仿官网落地页，再经 GoFile 链接诱导下载所谓最新版本客户端。
  2. **可执行文件与双后缀伪装**：落地载荷被命名为官方桌面安装程序（`.msi` / `.exe`）或伪装为 AI 使用教程与牛津课程报名表的双扩展名可执行文件（`.pdf.exe` / `.xlsx.exe`）。
* **真实诱骗原话 / 界面文案**：

> **【伪装安装包与诱饵文件命名原文】**
> * `"OpenAI Sora official version setup.msi"`（OpenAI Sora 官方版安装程序）
> * `"OpenAI ChatGPT-4.5 Version Free.msi"`（OpenAI ChatGPT-4.5 免费版）
> * `"Google Gemini AI Ultra Version Updata.msi"`（Google Gemini AI Ultra 版本更新）
> * `"Instructions for using today's AI.pdf.exe"`（今日 AI 使用指南）
> * `"Premium advertising course registration form from Oxford.exe"`（牛津高级广告课程报名表）

#### 阶段 3：静默加载恶意浏览器扩展与官网障眼法掩护

* **行为序列与强迫交互**：
  1. **浏览器进程接管与扩展注入**：以 Rilide Stealer V4 样本为例，受害者运行伪装 AI 安装的 `.msi` 后，安装器将载荷释放至伪装系统路径，关闭本机正在运行的 Chrome、Edge 与 Brave 进程，随后以加载伪装为「Google Translate」恶意扩展的方式重新拉起浏览器。
  2. **打开正版网页掩盖恶意意图**：重新启动浏览器时，安装脚本自动打开真实 AI 服务的官方网页（如 `gemini.google.com/app`），制造已成功安装客户端的假象以消除受害者怀疑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（主要依赖自动展示官方正版 AI 网页实施视觉障眼法）。

#### 阶段 4：跨平台凭据、会话与加密资产收割

* **行为序列与强迫交互**：
  1. **多家族协同窃密**：Rilide V4 针对 Chromium 内核浏览器持续监听浏览历史、截获 Facebook Cookie/令牌与登录凭证，并支持借脚本注入绕过 2FA 转移加密货币；Vidar 与 Nova Stealer 全面窃取浏览器密码、自动填充数据、信用卡信息与加密钱包（Nova 还具备录屏与 Discord 注入能力）；IceRAT 作为后门持续拉取挖矿程序或次级窃密木马。
  2. **社媒账号反哺循环**：窃取所得的 Facebook 账户与广告资产被攻击团伙用于接管新专页和续投赞助广告，支撑恶意广告战役在专页被封后迅速再生。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Rilide V4 安装器与扩展侧载结构**：伪装 Sora 的压缩包内含 `.msi` 安装包，部署时向伪装 Google 安装路径释放恶意扩展目录（含清单文件、内容脚本及高度混淆的后台窃密脚本）、批处理与 PowerShell 辅助启动脚本，并夹带记录 Facebook 账号与资金信息的电子表格（如 `88kus.xlsx`、`account_manager (20).xls`）。核心对抗手法在于重启浏览器强载未上架扩展，并同步打开正版 AI 官网掩蔽后台窃密。
* **MaaS 多载荷轮换对抗**：运营方依托黑产 MaaS 生态高频轮换 Rilide V4、Vidar、IceRAT 与 Nova Stealer 载荷，并批量启用仿冒域名集群与网盘分发，以规避单一特征查杀与域名封禁。
* **防御要点**：警惕社交媒体广告宣称提供纯网页 AI 服务「官方桌面版」的下载链接，在端侧严格限制非受管浏览器扩展加载、阻断双扩展名伪装可执行文件并强化 URL 信誉拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [AI meets next-gen info stealers in social media malvertising campaigns - Bitdefender](https://www.bitdefender.com/en-us/blog/labs/ai-meets-next-gen-info-stealers-in-social-media-malvertising-campaigns)
