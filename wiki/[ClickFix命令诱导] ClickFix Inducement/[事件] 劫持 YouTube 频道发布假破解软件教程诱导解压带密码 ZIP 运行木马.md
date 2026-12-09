# [事件] 劫持 YouTube 频道发布假破解软件教程诱导解压带密码 ZIP 运行木马

* **攻击类型**：高危权限与执行诱导 · 劫持社交视频频道 + 假冒破解软件教程诱骗下载运行窃密木马（Infostealer Distribution）
* **活跃时间与地区**：2022 年 11 月起持续激增（CloudSEK 2023 年 3 月披露，ESET 2024 年 7 月追踪更新）· 全球范围（覆盖多语种及印度、巴基斯坦等区域 SEO 标签）· 定量指标：自 2022 年 11 月起含窃密木马链接的 YouTube 视频环比月增 200%–300%；监测到每小时约 5–10 条新恶意破解教程视频上传；单一被劫持热门频道粉丝量可达 10 万+（如 18.4 万粉丝频道发布 AI 假教程数分钟内即获 120+ 次观看与 9 个点赞；ASEC 披露某被劫持频道粉丝达 80 万；历史上 Linus Tech Tips 曾有 1500 万粉丝频道遭会话 Cookie 劫持）；冷门被劫持账号上的恶意视频可存活逾 3 个月
* **涉事软件与样本**：
  * **仿冒诱饵软件/游戏**：Adobe Photoshop、Adobe Premiere Pro、Adobe After Effects、Autodesk 3ds Max、AutoCAD、游戏作弊工具与《Hogwarts》破解版等付费正版软件
  * **滥用平台与工具**：YouTube（月活超 25 亿）、AI 虚拟主播生成平台（Synthesia、D-ID / `studio.d-id.com`）、短链服务（`bit.ly`、`cutt.ly`）、网盘托管（`mediafire.com`）
  * **恶意家族**：Vidar、RedLine Stealer、Raccoon、Lumma Stealer（信息窃密木马）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：YouTube 频道劫持与自动化批量发片引流

* **行为序列与强迫交互**：
  1. 攻击者（Traffers 推广团伙）利用历史泄露凭据撞库、暴力破解、冒充 YouTube/Google 官方或商业赞助合作的钓鱼邮件，或通过窃密木马盗取浏览器会话 Cookie（可绕过 2FA，如 Linus Tech Tips 案例；部分钓鱼样本还会清除受害者 Cookie 迫使其重新输入凭据），批量接管现有 YouTube/Google 账号。
  2. 针对粉丝超 10 万的热门频道，劫持后立即批量上传 5–6 条（部分场景数分钟内发布数千条）破解软件教程视频，借订阅推送与大号公信力在号主找回前数小时内收割数百名受害者；针对不活跃冷门账号，则借其长期无人察觉实现超 3 个月持久化曝光。
  3. 攻击者以每小时 5–10 条的频率持续补传视频对冲平台下架，并利用 Synthesia、D-ID（`studio.d-id.com`）生成拟真 AI 主播讲解画面，同时堆砌软件关键词及多语种区域热门词（如印巴电视频道与节目名）操纵 YouTube 搜索推荐。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 劫持频道前：钓鱼邮件伪装成 YouTube 或 Google 官方通知，或以品牌赞助、商务合作邀约为幌子，附带声称载有合作条款的附件或链接诱导创作者交出账号权限。
> * 发布教程时：视频以免费下载 Photoshop、Premiere Pro、Adobe After Effects、Autodesk 3ds Max、AutoCAD 或游戏破解版的操作教程为题，借 AI 拟真主播与屏幕录屏营造可信度。

#### 阶段 2：伪造好评氛围与简介短链诱骗下载恶意压缩包

* **行为序列与强迫交互**：
  1. 视频发布后 1 小时内，攻击者通过自动化脚本在多条视频评论区批量刷入雷同好评，营造「亲测可用」的虚假社会认同，打消受害者疑虑。
  2. 引导观众展开视频简介栏，点击经 `bit.ly`、`cutt.ly` 混淆的短链接或 `mediafire.com` 等网盘链接，或直接触发恶意 ZIP 压缩包下载。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 评论区批量刷入雷同留言，声称视频中提供的破解版软件在其电脑上亲测运行成功。
> * 视频简介与评论区将恶意下载链接伪装为与教程配套的正规软件或资源包入口。

#### 阶段 3：诱导解压并执行伪装破解安装程序

* **行为序列与强迫交互**：
  1. 受害者将视频简介链接提供的伪装破解包（恶意 ZIP 文件及捆绑的可执行程序）下载至本地设备并按教程指引解压运行。
  2. 恶意载荷常经加壳与动态/加密字符串混淆处理，规避基于静态特征字符串的常规检测，待用户手动运行后在终端静默释出窃密木马（RedLine、Vidar、Raccoon 或 Lumma Stealer）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：全盘敏感凭据窃取与多平台账号连环收割

* **行为序列与强迫交互**：
  1. 窃密木马在受害主机静默收集并向攻击者 C2 服务器外传敏感资产，包括：浏览器保存的密码、Cookie、扩展程序数据、自动填充与信用卡信息；加密货币钱包文件与凭据；2FA 浏览器扩展数据；Telegram 会话与凭据；通过 File Grabber 抓取的本地 `.txt`、Word、Excel、PPT 等文档；以及系统 IP、时区、位置、硬件配置及木马路径（RedLine/Vidar）。
  2. 窃得的日志在地下论坛与 Telegram 频道中转售或复用，导致受害者的 Instagram、Facebook、X、Twitch、Steam 等多平台账号连环失陷，甚至反哺新一轮 YouTube 频道劫持。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Threat Actors Abuse AI-Generated Youtube Videos to Spread Stealer Malware - CloudSEK](https://www.cloudsek.com/blog/threat-actors-abuse-ai-generated-youtube-videos-to-spread-stealer-malware)
  * [Hijacked: How hacked YouTube channels spread scams and malware - ESET](https://www.eset.com/blog/en/home-topics/cybersecurity-protection/hijacked-hacked-youtube-channels-scams-malware)
