# [事件] 网页恶意广告与推送弹窗伪造McAfee高危病毒扫描警报恐吓中老年用户点击续费盗刷案

* **攻击类型**：金融欺诈 · 恐吓软件（Scareware）/ 恶意广告（Malvertising）/ 浏览器通知劫持与仿冒杀软订阅钓鱼（含 ClickFix 剪贴板执行变体）
* **活跃时间与地区**：2023 年 5 月—2026 年 10 月持续活跃 · 全球（以北美及英语区 Reddit 等社交平台用户报告为主，最常见于 Windows 桌面端，亦波及 macOS 与 Android 移动设备） · 定量指标：原文未披露具体发案数与涉案金额，但指出社交平台（尤其是 Reddit）大量从未在设备上安装过 McAfee 的用户均频繁遭遇此类弹窗与通知轰炸
* **涉事软件与样本**：
  * 仿冒品牌与伪造产品界面：`McAfee`、`McAfee SiteAdvisor®`、`McAfee Total Protection`、`Mcafee Total Security 20.9.139 (10 DEVICES)`（弹窗中存在大小写拼写异常 `Mcafee` 及虚构序列号 `4RJW - TC5M - V7RK - PED1`）
  * 引流与承载载体：合法高广告网站中的恶意广告轮播与强制跳转网络（报道点名 `Fandom Wiki`、`NexusMods`、`Krunker`、`Kijiji` 等站点访客曾被流氓广告网络强制重定向至全屏仿冒扫描页）、恶意站点、未验证的恶意浏览器扩展、网页推送通知权限滥用（Chrome `chrome://settings/content/notifications` 及 Safari / Firefox / Edge 通知白名单）
  * 本地关联广告软件/捆绑程序：`PC App Store`（或 `PCAPPSTORE`）程序或浏览器扩展（可在浏览器完全关闭的情况下持续在系统层弹出仿冒弹窗）
  * 衍生投毒与勒索/窃密渠道：虚假客服电话（Tech Support Scam）、伪造收银台与信用卡采集网页、恶意文件下载链接、以及高级变体中的 `ClickFix` 提示框（诱骗复制粘贴恶意字符串至设备 `PowerShell` 或 Windows“运行 / Run”对话框执行）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（恶意广告强制跳转、通知授权滥用或本地捆绑软件触发）

* **行为序列与强迫交互**：
  1. **网页与广告网络触发**：用户访问恶意网站（如盗版软件下载站、种子站、未经授权的流媒体站或成人站），或正常浏览广告密度较高的合法站点（如 `Fandom Wiki`、`NexusMods`、`Krunker`、`Kijiji`）时，嵌入页面广告轮播（ad rotation）的恶意广告脚本或流氓广告网络将浏览器强制重定向（forced redirect）至全屏伪造安全警报网页。
  2. **浏览器推送通知劫持**：攻击者利用伪造验证码（Fake CAPTCHA）或诱导性弹窗骗取用户点击允许浏览器推送通知权限，随后将仿冒通知直接推送至 Windows 或 Microsoft Edge 原生风格桌面通知栏，制造持续性系统告警假象。
  3. **恶意扩展与本地广告软件持久化**：部分受害者因安装未验证的可疑浏览器扩展、下载盗版或来源不明的软件而被植入本地捆绑软件/恶意广告软件（最典型为 `"PC App Store"` / `"PCAPPSTORE"`），导致即便关闭所有浏览器窗口，桌面仍会反复弹出虚假 McAfee 警告窗口。
* **真实诱骗原话 / 界面文案**：原文未单独披露初始引流跳转前的广告位原话，弹窗触发后的告警原话见阶段 2。

#### 阶段 2：端内恐吓交互（伪造“非法/感染网站”与“高危病毒/订阅过期”弹窗施压）

* **行为序列与强迫交互**：
  1. 网页或桌面强行弹出带有 McAfee 红白盾牌标识（含“McAfee An Intel Company”或“SiteAdvisor®”字样）的假冒警告框或全屏扫描界面，即使受害者设备根本未安装 McAfee 杀毒软件。
  2. **病毒扫描恐吓变体**：红色顶栏警告用户“访问了非法受感染网站”，声称电脑正面临病毒感染风险，要求用户立即点击醒目的绿色“Scan（扫描）”按钮继续安全浏览，或展示 `"McAfee critical virus alert"` 字样制造紧迫与恐慌情绪。
  3. **订阅过期恐吓变体**：在页面顶部横幅醒目标注订阅已过期（如伪造过期日期 `January 17, 2023`），称电脑已处于无防护状态、极易受到各类病毒与恶意软件侵害，同时列出虚假产品版本号（`Mcafee Total Security 20.9.139 (10 DEVICES)`）、虚构 16 位序列号（`4RJW - TC5M - V7RK - PED1`）及 `(-50%)` 续费折扣，催促点击底部蓝色“Renew Subscription（续费订阅）”按钮。
  4. 在部分变体中，弹窗并非引导续费，而是直接列出虚假“McAfee 客户支持电话号码”，要求用户立即拨打电话处理病毒或账单异常。
* **真实诱骗原话 / 界面文案**：

> **【报道披露高频弹窗核心警报词】**
> * `"McAfee critical virus alert"`（McAfee 高危病毒警报）
> * `"Renew McAfee subscription"`（续费 McAfee 订阅）
>
> **【仿冒 McAfee 安全警报弹窗界面逐字原话（见下方报告实景截图）】**
> * `"Security Alert"`（安全警报）
> * `"You've visited illegal infected website"`（您访问了非法的受感染网站）
> * `"You have visited unsafe site with illegal content"`（您访问了包含非法内容的不安全网站）
> * `"Your PC is at risk of being infected by viruses"`（您的个人电脑正处于被病毒感染的风险之中）
> * `"To continue browsing safely - perform an antivirus scan"`（为了继续安全浏览——请执行杀毒扫描）
> * `[按钮]` `"Scan"`（扫描）
>
> **【仿冒 McAfee 订阅过期弹窗界面逐字原话（见下方报告实景截图）】**
> * `"McAfee | An Intel Company | SiteAdvisor®"`
> * `"Your McAfee Subscription has Expired!"`（您的 McAfee 订阅已过期！）
> * `"Your subscription of McAfee Total Protection has expired on January 17, 2023."`（您的 McAfee Total Protection 订阅已于 2023 年 1 月 17 日过期。）
> * `"After the expiry date has passed your computer will become susceptible to many different virus threats."`（过期日期过后，您的计算机将容易受到多种不同病毒威胁的侵害。）
> * `"Your PC is unprotected, it is exposed to viruses and other malware ..."`（您的个人电脑未受保护，正暴露于病毒及其他恶意软件之中……）
> * `"Available (-50%) Renewal Discount:"`（可用续费折扣（-50%）：）
> * `"Mcafee Total Security 20.9.139 (10 DEVICES) — Serial Number: 4RJW - TC5M - V7RK - PED1"`（Mcafee Total Security 20.9.139（10 台设备）——序列号：4RJW - TC5M - V7RK - PED1）
> * `[按钮]` `"Renew Subscription"`（续费订阅）

![阶段 2 实景（报告原图）：仿冒 McAfee Security Alert 非法感染网站警告与绿色 Scan 按钮弹窗](../../../assets/report_screenshots/p3_ff/cybernews-com-e0c3c18ff9_f4684dc6.png)

![阶段 2 实景（报告原图）：仿冒 McAfee SiteAdvisor 订阅过期弹窗（含伪造过期日期、虚构序列号及 Renew Subscription 按钮）](../../../assets/report_screenshots/p3_ff/cybernews-com-e0c3c18ff9_01241149.png)

#### 阶段 3：诱导点击跳转、恶意下载或 ClickFix 终端执行

* **行为序列与强迫交互**：
  1. 受害者在恐慌驱动下点击弹窗中的 `"Scan"`、`"Renew Subscription"` 或弹窗任意位置（除右上角关闭按钮 `X` 外），页面立即将其重定向至外部钓鱼或恶意软件分发站点。
  2. **ClickFix 高级交互变体**：在更具危险性的案例中，点击伪造弹窗上的界面元素会触发 `"ClickFix"` 提示框，诱导受害者手动复制恶意命令字符串并将其粘贴到 Windows 设备的 `PowerShell` 或“运行（Run）”对话框中直接执行真实恶意软件。
  3. **电诈转接变体**：若受害者拨打弹窗中显示的虚假客服支持电话，冒充 McAfee 技术支持的诈骗分子将在通话中套取其个人敏感信息或引导后续资金操作。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 弹窗及虚假客服催促受害者立即点击扫描清除威胁、购买所谓防病毒续费服务，或在 `ClickFix` 提示引导下将恶意字符串复制粘贴进 `PowerShell` 或 Run 对话框以“处理警报”。

#### 阶段 4：凭据窃取、盗刷收割与设备沦陷

* **行为序列与强迫交互**：
  1. **钓鱼收银台盗刷**：受害者被重定向至高仿购买/续费网站，在“提供杀毒服务”的幌子下被要求输入个人信用卡信息及敏感隐私资料，导致资金被直接盗刷或购买根本无效的虚假服务。
  2. **恶意软件驻留**：若受害者经弹窗下载并运行了所谓“清理/安装程序”，或通过 `ClickFix` 在 `PowerShell`/Run 对话框执行了恶意命令，设备将被植入真实恶意软件、浏览器劫持程序或持久化广告软件；即使在移动端（iOS/Android），恶意站点留下的持久化重定向 Cookie 也会导致浏览器持续跳转。
* **真实诱骗原话 / 界面文案**：原文未披露欺诈收银台表单及恶意下载页的逐字文本。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [How to Get Rid of Fake McAfee Virus Pop-Ups (Scareware Analysis) - Cybernews](https://cybernews.com/malware/remove-mcafee-virus-pop-ups)
