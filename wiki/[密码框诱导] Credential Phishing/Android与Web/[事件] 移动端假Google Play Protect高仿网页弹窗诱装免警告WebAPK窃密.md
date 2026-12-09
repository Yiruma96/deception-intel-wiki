# [事件] 移动端假Google Play Protect高仿网页弹窗诱装免警告WebAPK窃密

* **攻击类型**：密码框诱导 · 滥用渐进式 Web 应用（PWA）与 Android `WebAPK` / iOS 主屏幕书签机制的移动端高仿应用钓鱼（借高仿 Google Play / Play Protect 网页弹窗绕过“未知来源应用安装”警告）
* **活跃时间与地区**：2023 年 7 月（波兰 CSIRT KNF 首次披露同类 PWA 钓鱼手法）— 2023 年 11 月（ESET 在捷克首次观测到本土战役）— 2024 年 7 月（持续追踪并扩展至匈牙利与格鲁吉亚，2024 年 8 月由 ESET 研究员 Jakub Osmani 公开披露完整报告） · 捷克、匈牙利、格鲁吉亚（波兰亦曾出现先期同类活动） · 定量指标：ESET 后端基础设施与 C&C 溯源确认至少存在 **2 支不同威胁团伙（Two different threat actors）**分别运营独立活动，面向三国多家主流金融机构客户端发起定向凭据收割。
* **涉事软件与样本**：受仿冒品牌与平台：Google Play Store / Google Play Protect 下载更新界面，以及捷克（如 `ČSOB`、`Česká spořitelna / George`）、匈牙利（`OTP Bank`）、格鲁吉亚（如 `TBC Bank`）与区域性银行（如相关报导提及之 `Tatra banka`）移动端网银客户端；恶意分发与 C&C 域名：`play-protect[.]pro`（托管 IP `188.114.96[.]9`，Cloudflare）、`csas.georgecz[.]online`、`blackrockapp[.]eu`、`cyrptomaker[.]info`、`hide-me[.]online`；技术载体：基于 `manifest.json` 封装的跨平台 PWA、Android Chrome 静默生成的 `WebAPK` 与 iOS Safari 主屏幕 PWA；关联样本检测名：`Android/Spy.Banker.CIC`、`Android/Spy.Banker.CLW`（以及同期关联基础设施提及的 `NGate` 家族）；数据外传通道：常规 C&C Web 管理面板与基于官方 Telegram API 的 Telegram 机器人（Telegram Bots）；无本地挂载单包样本。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：自动化语音外呼、短信群发与社交媒体广告多渠道引流

* **行为序列与强迫交互**：
  1. **自动化语音外呼（Automated Voice Calls / Robocalls）**：攻击者向目标银行用户拨打自动化语音电话，谎称其设备上的网银应用已过时（outdated banking app），诱导受害者在手机拨号键盘按下指定按键以接收“新版更新链接”短信。
  2. **广撒网短信钓鱼（Smishing）**：向捷克等地手机号码大规模群发附带社会工程学话术与钓鱼链接的 SMS 短信，诱导点击升级或登录核验。
  3. **Meta 平台恶意广告（Malvertising）**：在 Facebook、Instagram 等 Meta 社交平台上投放高仿银行安全更新或限期活动广告，内嵌明确的行动号召（CTA）按钮诱导用户点击跳转至仿冒应用商店页面。
* **真实诱骗原话 / 界面文案**：

> **【Meta 恶意广告行动号召按钮文案】**
> * `"download an update below"`（在下方下载更新）
>
> **【原文转述话术】**
> * 自动化语音外呼向目标受害者发出告警，声称其手机上的网银 App 已经过期，要求受害者按提示数字键并通过后续收到的短信链接下载安装更新。

#### 阶段 2：高仿 Google Play 网页弹窗诱导免警告安装 WebAPK 与 iOS PWA

* **行为序列与强迫交互**：
  1. **高仿商店与银行着陆页渲染**：受害者点击广告或短信链接后，移动端浏览器加载伪装成官方 Google Play 商店下载页或银行官方更新页的第三方网站（例如 `play-protect[.]pro`、`csas.georgecz[.]online` 等）。
  2. **Android 端借 Chrome 生成免警告 `WebAPK`**：当 Android 受害者点击页面上的更新或安装按钮时，攻击者并不下发传统 `.apk` 文件（从而完全规避 Android 系统“允许安装来自未知来源的应用”安全警告与高摩擦授权步骤），而是通过 PWA 安装提示触发 Chrome 在后台静默打包生成一个合法形式的 `WebAPK` 容器；该 `WebAPK` 安装后在系统应用信息中甚至呈现“仿佛来自 Google Play 商店安装”的外观效果。
  3. **iOS 端动画弹窗诱导“添加到主屏幕”**：当 iOS 受害者访问同一钓鱼站点时，页面展示高度仿真的系统样式动画引导遮罩，诱导用户点击 Safari 菜单将其手动“添加到主屏幕（Add to Home Screen）”，利用苹果生态内置 Web 应用能力打破用户对“无法从第三方网页安装应用”的心理防线。
* **真实诱骗原话 / 界面文案**：

> **【iOS 主屏幕安装引导与旧档关联提示文案】**
> * `"Add to Home Screen"`（添加到主屏幕）
> * `"download an update below"`（在下方下载更新）

#### 阶段 3：脱离浏览器地址栏的独立全屏高仿网银界面诱导输密

* **行为序列与强迫交互**：
  1. 安装完成后，受害者手机桌面生成一个与目标正版银行（如 ČSOB、George、OTP Bank、TBC Bank）高度一致的独立应用图标，脱离传统网页书签外观。
  2. 受害者点击桌面图标打开该 PWA / `WebAPK`，应用以独立全屏窗口模式（Standalone Mode）启动，完全隐藏常规移动浏览器的地址栏、URL 域名与证书异常指示。
  3. 界面像素级复刻目标银行移动端网银登录框，在无浏览器安全视觉线索的环境下诱导受害者输入网银账号、登录密码及敏感认证凭据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面字段逐字文案。

#### 阶段 4：双团伙基础设施分流回传与网银凭据收割

* **行为序列与强迫交互**：
  1. 受害者在伪造的独立全屏应用内提交登录凭据与个人敏感数据后，前端脚本立即执行实时外传。
  2. ESET 对后端通信的溯源分析表明，至少两支不同威胁团伙分别运营各自的数据回传通道：其中一类通过传统的 C&C Web 管理面板集中记录并管理受害者凭据；另一类则直接调用官方 Telegram API，由 Telegram 机器人（Telegram Bots）将窃取的银行登录凭据实时推送至攻击者控制的 Telegram 群聊中。
  3. 攻击者随即利用实时截获的凭据登录受害者真实网银账户，完成资金盗转与金融欺诈变现。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET Research: Be Careful What You Pwish For - Phishing in PWA](https://www.eset.com/blog/en/research/be-careful-what-you-pwish-for-phishing-in-pwa-applications)
