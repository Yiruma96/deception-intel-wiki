# [事件] 仿冒Claude Max免费升级页借BitB假弹窗窃取Google凭据

* **攻击类型**：AI 订阅免费升级诱饵钓鱼与浏览器内浏览器（Browser-in-the-Browser, BitB）页内自绘伪造 Google 登录弹窗，叠加单向登录漏斗与前置假人机验证窃取 Google 账号凭据及付费 AI 额度
* **活跃时间与地区**：2026 年 9 月披露（Malwarebytes 威胁情报团队发布分析；同期背景下 Microsoft 于 2026 年 6 月报告仿冒 ChatGPT、Claude、DeepSeek、Copilot 的钓鱼/恶意广告活动增多，Unit 42 亦于同年 6 月披露利用可拖拽假浏览器窗口针对 Microsoft 365 用户的 BitB 攻击） · 全球 · 诱饵宣称庆祝用户突破 **1 亿**免费发放 **10,000 个**为期 1 个月的 **Claude Max**（页面标题为 `Claude — Max ×20 free`，属最高用量付费方案；Claude 付费方案起价每月 **\$20**，高用量档位价格更高）订阅名额，前端倒计时伪造宣称仅剩 **不足 750 个**（截图底部进度条显示 700 余个剩余、9,270 余人今日已领取）
* **涉事软件与样本**：被仿冒品牌与服务包括 **Anthropic / Claude（Claude Max ×20）** 及 **Google Accounts（假地址栏 `https://accounts.google.com/v3/signin/identifier?continue=http...`）**；攻击页面通过一行代码从外部服务加载伪装成“可复用登录小部件（reusable sign-in widget）”的恶意脚本（源码内含俄语注释）；原文未披露具体涉诈域名或本地样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流

* **行为序列与强迫交互**：
  1. **瞄准免费 AI 额度需求设饵**：由于 Claude 付费方案每月 \$20 起且高用量档位更为昂贵、免费账号用量受限，攻击者搭建高仿 Anthropic / Claude 风格的钓鱼活动页（标签页标题为 `Claude — Max ×20 free`），吸引希望免费获取高阶 AI 订阅的访客。
  2. **多维信任背书与“无卡免付费”消戒心**：页面高度还原 Anthropic 官方 Logo 与品牌配色，堆砌虚构的五星用户评价，并在长页脚中放入几乎全部跳转至真实 Anthropic 官方页面的超链接以制造极强可信度；同时在 FAQ 中反复承诺“无需提供任何支付/银行卡信息”，且页面确实不包含任何银行卡表单或软件下载，借此打消将“索要卡号”等同于诈骗的访客戒心。
  3. **纯前端伪造名额稀缺紧迫感**：页面展示一个名额计数器，宣称 10,000 个免费名额仅剩不到 750 个且每隔数秒自动减少数个；实际上该数字完全在浏览器本地生成，刷新网页即重置，使每位访客都看到同样人为制造的紧迫短缺假象。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 钓鱼活动页宣称 Anthropic 用户已突破 1 亿，为答谢用户限量赠送 10,000 个免费 1 个月 Claude Max 最高用量订阅名额，当前仅剩不足 750 个且持续递减；FAQ 栏目反复承诺领取过程无需填写任何支付信息（no payment details are needed）。

#### 阶段 2：端内强制交互漏斗拦截替代方式并导流至 Google 登录

* **行为序列与强迫交互**：
  1. 受害者点击领取后，网页中央弹出仿冒 Anthropic 风格的登录模态框（`"Sign in to claim"`），提示使用个人账号登录以激活免费的 Claude Max ×20 订阅，表面上提供「Sign in with Google」「Continue with Apple」以及「邮箱登录」三种入口。
  2. **屏蔽 Apple 登录**：当受害者点击「Continue with Apple」时，页面立刻在按钮下方弹出预置红框提示，谎称 Apple 登录方式暂时不可用，要求尝试其他登录方式。
  3. **劫持邮箱输入框**：无论受害者在邮箱输入框中输入什么个人或工作邮箱并点击「Sign in with email」，前端脚本都会直接丢弃输入内容，转而强制触发「Sign in with Google」按钮——所有交互路径均被强迫收束至唯一的 Google 登录入口。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Claude 领取登录弹窗界面原话（源自报告实景截图）】**
> * `"Sign in to claim"`（登录以领取）
> * `"Activate your free Claude Max ×20 subscription with your account"`（使用您的账号激活免费 Claude Max ×20 订阅）
> * `"Sign in with Google"`（使用 Google 登录）
> * `"Continue with Apple"`（通过 Apple 继续）
> * `"Apple sign-in is temporarily unavailable. Please try another method."`（Apple 登录暂不可用。请尝试其他方式。）
> * `"Enter your personal or work email"` / `"Sign in with email"`（输入您的个人或工作邮箱 / 使用邮箱登录）
> * `"By continuing, you agree to Anthropic's Consumer Terms and Usage Policy, and acknowledge their Privacy Policy."`（继续即表示您同意 Anthropic 的消费者条款及使用政策，并确认其隐私政策。）

![阶段 2 实景（报告原图）：仿冒 Claude Max ×20 免费领取登录弹窗屏蔽 Apple 登录并提示暂不可用，强迫访客点击 Google 登录](../../assets/report_screenshots/p2_cred/www-malwarebytes-com-647b62a632_a593574d.png)

#### 阶段 3：页内渲染 BitB 伪造 Google 地址栏弹窗与假人机验证门禁

* **行为序列与强迫交互**：
  1. 点击「Sign in with Google」后，页面并不会弹出真实的第三方 OAuth 独立浏览器窗口，而是在当前网页标签页内部直接绘制出一个“浏览器内浏览器（BitB）”深色伪造窗口（此时真实浏览器顶部的地址栏仍一直停留在钓鱼网站域名）。
  2. 该伪造窗口支持在网页画布内自由拖拽（但无法拖出当前网页边界），顶部伪造了 Google 图标与标题栏 `"Sign in - Google Accounts"`、关闭按钮，以及带有安全锁标（padlock）和拼写完全正确的 Google 登录 URL（`https://accounts.google.com/v3/signin/identifier?continue=http...`），专门欺骗习惯检查弹窗锁标与地址栏文字的用户。
  3. 假窗口并未直接显示密码框，而是先展示一道“快速安全检查 / 人机验证”界面（`"Verify it's you"` + `"I'm not a robot"` 复选框），一方面打消访客疑虑，另一方面用来阻挡自动化安全扫描器触及下一阶段的账密表单。
  4. 受害者勾选假人机验证后，进入后续假冒 Google 账号密码输入流程并提交个人 Google 凭据。
* **真实诱骗原话 / 界面文案**：

> **【BitB 伪造 Google 弹窗与人机验证界面原话（源自报告实景截图）】**
> * 伪造窗口标题栏：`"Sign in - Google Accounts"`（登录 - Google 账号）
> * 伪造地址栏：`"https://accounts.google.com/v3/signin/identifier?continue=http..."`
> * `"Verify it's you"`（验证是您本人）
> * `"Complete a quick security check to continue to your account."`（完成快速安全检查以继续访问您的账号。）
> * `"I'm not a robot"`（我不是机器人）

![阶段 3 实景（报告原图）：钓鱼页内自绘深色 BitB 伪造 Google 登录窗口，含假锁标、高仿 Google 网址与“Verify it's you”假人机验证步骤](../../assets/report_screenshots/p2_cred/www-malwarebytes-com-647b62a632_9c2bdfa4.png)

#### 阶段 4：Google 账号接管与付费 Claude AI 额度窃取

* **行为序列与强迫交互**：
  1. 受害者在 BitB 假弹窗中提交的 Google 账号与密码被恶意小部件实时窃取；即便受害者事后关闭网页标签页也无法撤销已完成的凭据泄露。
  2. 攻击者通过掌控 Google 账号，直接获得受害者邮箱、云端文档以及其他绑定该邮箱的第三方服务密码重置邮件的访问权。
  3. 若受害者此前使用 Google 账号单点登录 Claude，攻击者还将顺势接管其真实 Claude 账号及付费订阅的高价值 AI 使用额度（Malwarebytes 此前一个月刚披露过窃密木马劫持 Claude 账号并盗用受害者付费算力额度的黑产变现手法）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方话术。

---

### 真实样本静态逆向与代码对抗特征

*(注：Malwarebytes 报告对页面前端及外部脚本进行了代码级核查，未公开完整原始代码文本，以下忠实保留报告披露的技术实现与对抗细节：)*

* **一行代码加载外部 SaaS 化可复用钓鱼小部件**：运营者搭建该高仿站点的技术门槛极低，页面核心恶意功能仅通过一行代码从外部服务加载；该外部服务将自身包装为“可复用登录小部件（reusable sign-in widget）”并提供完整的安装部署说明。
* **俄语源码注释与深色窗口抗闪烁工程优化**：恶意小部件代码内部包含俄语编写的注释，且注释中直接将攻击目标称作“受害者（victim）”；其中一条注释专门记录了优化细节——此前深色主题（dark-themed）的伪造浏览器弹窗在加载瞬间会出现短暂白屏闪烁（flash white），因此新版小部件改为提前预取目标主题配色以消除加载闪烁，表明该组件属于长期维护、产品化的成熟攻击工具链。
* **前端交互劫持与反扫描门禁**：
  * 名额倒计时数值在客户端浏览器内本地生成并定时递减，刷新页面即复位，无任何服务端库存校验。
  * Apple 登录按钮绑定静态不可用提示，邮箱表单提交事件丢弃用户输入并重定向触发 Google 登录入口。
  * BitB 弹窗前置伪造人机验证步骤（`"Verify it's you"`），用于延迟或阻断自动化爬虫与安全检测扫描器进入后续密码窃取页。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Fake Claude Max giveaway hides a Google account phishing trap - Malwarebytes](https://www.malwarebytes.com/blog/threat-intel/2026/09/fake-claude-max-giveaway-hides-a-google-account-phishing-trap)
