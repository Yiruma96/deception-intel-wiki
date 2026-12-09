# [事件] 电竞赛事网站利用Browser-in-the-Browser绘制假Steam带锁地址栏弹窗盗号

* **攻击类型**：凭据钓鱼（Credential Phishing）/ 浏览器内嵌浏览器伪造弹窗（Browser-in-the-Browser, BitB）+ 实时中间人双因素令牌劫持
* **活跃时间与地区**：2022 年 7 月起大规模活跃（Group-IB 分析报告发布于 2022 年 9 月 13 日；BitB 攻击技术由安全研究员 `mr.d0x` 于 2022 年春首次公开） · 面向全球 Steam 游戏玩家及地下黑产协作团伙 · 原文披露定量指标：仅 2022 年 7 月单月，CERT-GIB 即识别出超过 **150** 个仿冒 Steam 的欺诈钓鱼资源；Steam 平台当时拥有超过 **1.2 亿**用户及 **50,000** 余款游戏，新手账号市场价值数十美元，顶级玩家账号价值达 **10 万至 30 万美元**；原文援引受害者自述损失包括「购买超过 100 款游戏且充值捐赠超过 200 美元」及「消费数百美元购买至少 20 款游戏及附加内容」；地下招工频道宣称分成比例最高提至 **95%**、私密频道准入押金 **15 美元**、招募年满 **14 岁**人员并计划招满 **35** 名稳定成员。
* **涉事软件与样本**：仿冒平台为 Valve 旗下 **Steam**（以及借用的第三方电竞平台授权样式如 `challengermode.com`）；钓鱼套件核心文件为 `index.html`、`steam.html`、`fnqduadizanu.js`、`steam.js`；目标游戏生态覆盖 *Counter-Strike (CS:GO)*、*Dota 2*、*League of Legends (LoL)*、*PUBG*、*Rust*、*TF2*、*H1Z1*；C2 服务器通信域名配置于 `steam.html` 中的 `$domainToLogin` 与 `$loginLink` 字段；地下协同与日志分发依托地下论坛（提及 LZT 市场）、Telegram 频道/机器人（自动回传 `logs` 与 `maFiles`）及 Discord（原文未披露具体钓鱼域名及样本哈希）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：地下黑产招工与外部诱饵引流接触

* **行为序列与强迫交互**：
  1. 攻击团伙在地下论坛与 Telegram 频道秘密招募执行引流的合作人员（Worker），不公开发售 PaaS 钓鱼套件，而是以最高 **95%** 分成、自动交付账密日志与 `maFiles` 令牌的 Telegram 机器人、后台面板手册及「Anti KT」防封系统作为诱因，要求年满 14 岁且缴纳 **15 美元**保证金入群，并通过 Telegram 或 Discord 协调行动。
  2. 团伙成员向目标 Steam 玩家批量发送诱骗私信，邀请其加入 *LoL*、*CS*、*Dota 2* 或 *PUBG* 战队参赛、为喜爱战队投票或购买打折电竞赛事门票。
  3. 另一类常见引流手法是在热门游戏实况或录播视频（如 YouTube 视频画面内嵌广告及视频简介区）中投放重定向链接，诱导观众点击外部网页免费领取游戏皮肤（in-game skin）。
  4. 受害者点击链接后进入主题多变的诱饵落地页（`index.html`），页面上几乎所有交互按钮（如「通过 Steam 登录」）均绑定了触发伪造弹窗的函数 `window.$oA()`。
* **真实诱骗原话 / 界面文案**：

> **【地下论坛与 Telegram 团伙招工原话】**
> * `"Hiring workers for Steam Phishing"`（“招募 Steam 钓鱼推广人员”）
> * `"We hold regular events to increase the payoff percentage to 95%. 1 log = bot switch. Anti KT system"`（“我们定期举办活动将分成比例提高到 95%。1 条日志 = 切换机器人。防封（Anti KT）系统”）
> * `"We work with Rust, CS:GO, Dota, TF2, H1Z1 – payoffs – and any help we can provide (with some exceptions, of course)... As soon as we recruit 35 trustworthy workers, we’ll have all kinds of bonuses and such."`（“我们开展 Rust、CS:GO、Dota、TF2、H1Z1 业务——提供分赃兑付以及一切协助……一旦招满 35 名可靠成员，就会发放各种奖金。”）
> * `"Welcome to our Telegram channel. We offer a brand new, super efficient scam scheme... WE ACCEPT ANYONE OVER 14... However, we will need a security deposit of $15 to guarantee that you won’t abandon us after receiving the admin panel and website database access."`（“欢迎来到我们的 Telegram 频道。我们提供全新高效方案……凡年满 14 岁均可加入……但需要缴纳 15 美元安全押金，以确保你拿到管理面板和网站数据库访问权限后不会失联。”）
>
> **【原文转述话术】**
> * 攻击者向玩家发送邀请参加 LoL、CS、Dota 2 或 PUBG 电竞赛事、为心仪战队投票或购买低价赛事门票的诱骗信息，或在热门游戏视频画面与简介中宣称访问指定网页即可领取免费游戏内皮肤。

#### 阶段 2：页内 DOM 自绘高仿带锁地址栏的伪 Steam 授权弹窗（BitB）

* **行为序列与强迫交互**：
  1. 受害者点击诱饵页面中的登录按钮后，脚本调用 `fnqduadizanu.js` 内的 `window.$oA()`（由混淆后的 `E()` 函数挂载）。脚本向 `steam.html` 配置的 C2 地址发起由伪随机函数 `A(8)` 构造的请求，依据服务端返回的 `window.$authType` 值决定弹出形态。
  2. 在 BitB 伪造模式下，页面不调用 `window.open` 创建真实浏览器新窗口或新标签页（从而避开浏览器的弹窗拦截策略），而是直接在当前页面 DOM 中通过 `document.createElement` 绘制一个外观与操作系统浏览器弹窗几乎无异的假窗口。
  3. 该伪造窗口仅由三部分构成：仿窗口标题栏与控制按钮（“最小化”和“关闭”按钮可点击，但“最小化”实际直接关闭窗口，且无法调整大小或最大化）、伪造地址栏（显示与 Steam 官方完全一致的合法 URL 文本，支持鼠标选中、复制并在新标签页打开，同时展示一张静态的 SSL 安全锁图标，点击锁图标无证书详情弹出，亦无法在地址栏输入跳转新网址），以及通过 `<iframe>` 嵌入的 `steam.html`（由 `index.html` 中的 `window.$sd` 变量指定，方便快速切换仿冒品牌）。
  4. 假窗口支持在浏览器可视区内部拖拽移动（受限无法拖出主浏览器边界或覆盖主浏览器顶部工具栏）；同时因为 Steam 官方第三方授权本就习惯采用独立小窗登录，且假页面完整复刻了官方 27 种界面语言自动适配与切换功能以及「第三方授权不共享账户密码」的合规提示，极易令玩家信以为真。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Steam 第三方授权弹窗界面原文】**（以报告还原的仿冒 `challengermode.com` 登录框为例）
> * `"Log in using your Steam account on challengermode.com"`（“使用您的 Steam 账户登录 challengermode.com”）
> * `"If you access challengermode.com via Steam: – Your Steam account data will not be shared with third parties – A unique digital identifier will be sent to challengermode.com. This means that challengermode.com will be able to identify your Steam profile and access any profile information that you have made public – challengermode.com will receive access to any public information on your Steam profile. By pressing Log In, you agree to share this data"`（“如果您通过 Steam 访问 challengermode.com：——您的 Steam 账户数据不会与第三方共享——将向 challengermode.com 发送唯一数字标识符，这意味着 challengermode.com 可识别您的 Steam 个人资料并访问公开信息——challengermode.com 将获权访问您 Steam 个人资料上的公开信息。点击登录即表示您同意共享此数据”）

#### 阶段 3：实时透传账密并同步回显官方报错信息

* **行为序列与强迫交互**：
  1. 受害者看见假地址栏中显示官方域名与 SSL 锁图标后放松戒备，在 `steam.html` 表单中填写 `Steam username` 与 `Password` 并点击 `Log in`（页面其余辅助链接与按钮均被脚本禁用，仅保留登录提交与 27 国语言切换功能）。
  2. `steam.js` 不对账密做任何本地校验，直接将明文凭据实时发往 `$domainToLogin` 与 `$loginLink` 指定的攻击者 C2 服务器；C2 后台同步向真实 Steam 登录接口自动提交该组账密。
  3. 若真实 Steam 返回验证失败（C2 下发非常规/其他错误状态码），钓鱼页立即在假弹窗内回显与 Steam 官方完全一致的红色报错提示，诱导受害者核对并重新输入正确密码。
* **真实诱骗原话 / 界面文案**：

> **【假登录表单与实时报错原文】**
> * `"Steam username"` / `"Password"` / `"Log in"`（“Steam 用户名” / “密码” / “登录”）
> * `"Incorrect account name or password"`（“账户名称或密码错误”）

#### 阶段 4：实时劫持 Steam Guard 双因素及短信验证码并洗劫库存

* **行为序列与强迫交互**：
  1. 一旦 C2 后台在真实 Steam 端通过第一步账密校验，立即向钓鱼前端返回状态码 `85`，前端随即切换渲染 **Steam Guard 双因素验证码（2FA）输入界面**，诱导受害者填入手机端推送或令牌应用生成的动态验证码。
  2. 若受害者输错 2FA 码（C2 返回状态码 `88`），界面提示错误并要求重新输入；若真实 Steam 端触发异常登录风控并向受害者手机发送短信验证码（C2 返回状态码 `987`），前端则切换为 **SMS 短信验证码输入框**，由 `steam.js` 通过正则表达式校验证件码长度（5 位或 7 位字符）后实时传回 C2。
  3. 当 C2 返回成功状态码（`0`、`1`、`69`、`74`、`92`、`988`）完成真实 Steam 会话登录后，前端将受害者跳转至 C2 指定的合法落地 URL 掩饰异常；后台则由 Telegram 机器人自动分发凭据日志与 `maFiles` 文件，迅速接管账号并转移高价游戏饰品库存。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 当受害者启用双因素认证时，弹窗向其请求输入由手机应用推送生成的 Steam Guard 验证码；若官方安全系统触发短信二次验证，页面随即切换弹出短信验证码输入框，要求填写 5 位或 7 位动态代码。

---

### 真实样本静态逆向与代码对抗特征

* **精简无后端纯静态套件架构**：分析的 Steam BitB 钓鱼套件不依赖传统 PHP 后端脚本，仅由两张核心 HTML 页面（`index.html`、`steam.html`）与若干 JavaScript 脚本（包括 `fnqduadizanu.js` 与 `steam.js`）构成，且未部署针对安全研究人员的地理或 UA 访问限制，以牺牲单站存活时长换取低成本快速复制与广撒网投递。
* **模块化入口与品牌快切机制**：
  * 诱饵落地页 `index.html` 仅需满足三个要素即可运转：引入假窗口生成脚本 `fnqduadizanu.js`、关联表单页 `steam.html`、在页面按钮绑定调用 `window.$oA()`。其余外观内容可零成本任意替换。
  * 通过在 `index.html` 中设置变量 `window.$sd` 指定 `<iframe>` 加载的表单文件，攻击者无需修改 JS 核心逻辑即可随时切换所仿冒的品牌登录页面。
* **假窗口动态生成与混淆逻辑（`fnqduadizanu.js`）**：
  * 脚本加载时将混淆后的函数 `E()` 赋值给全局方法 `window.$oA`；初始化代码采用单数组集中存储元素并通过函数索引访问的方式进行混淆以增加静态分析难度。
  * 点击触发后，脚本使用伪随机函数 `A(8)` 拼接请求路径访问 `steam.html` 中指定的 C2 服务器，并根据返回值 `window.$authType` 分支执行：通过 `document.createElement` 在当前 DOM 构造伪造浏览器窗口，或降级调用 `window.open` 打开真实新窗口。
* **数据窃取与 C2 状态机联动（`steam.js` & `steam.html`）**：
  * `steam.html` 中的 `$domainToLogin` 与 `$loginLink` 字段硬编码了接收窃密数据的 C2 服务器地址；`steam.js` 对账号密码原样透传，仅对 2FA 与 SMS 验证码执行长度（5 或 7 个字符）及正则表达式校验。
  * C2 服务器实时向 Steam 官方回放凭据后，依据下发状态码动态驱动钓鱼页面进入下一交互状态：

| C2 返回状态码 | 含义与前端交互动作 |
| --- | --- |
| `85` | 第一阶段账密验证成功，前端切换展示 2FA 令牌输入表单 |
| `88` | 第二阶段 2FA 验证失败，前端显示 2FA 错误提示并要求重输 |
| `987` | 触发官方安全风控并向受害者发送短信，前端切换展示 SMS 验证码输入表单 |
| `0`, `1`, `69`, `74`, `92`, `988` | 认证完全成功，按 C2 响应体指定的目标 URL 执行重定向 |
| 其他值 | 第一阶段账密校验失败，前端回显账密错误提示表单 |

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Group-IB: Letting Off Steam Browser-in-the-Browser Phishing Analysis](https://www.group-ib.com/blog/steam)
