# [sample] Web 2026-04 PureRAT 仿 Booking.com 假人机校验与全局复制劫持 HTML 实样（21c07c68）

* **攻击类型**：ClickFix 命令诱导 · 仿冒酒店平台人机校验与动态剪贴板劫持
* **活跃时间与地区**：首次捕获日期 `2026-04-22`（来源：MalwareBazaar 在野样本）· 面向全球酒店前台与民宿运营人员；原档案未披露具体感染数量及涉案金额
* **涉事软件与样本**：仿冒在线预订平台 `Booking.com` 安全校验页（热链 `hxxps://upload[.]wikimedia[.]org/wikipedia/commons/thumb/d/dd/Booking.com_Logo.svg/2560px-Booking.com_Logo.svg.png`、`hxxps://cdn[.]worldvectorlogo[.]com/logos/bookingcom-1[.]svg` 及 `cdnjs[.]cloudflare[.]com` FontAwesome 6.0.0-beta3 样式表）；关联恶意家族 `PureRAT-BookingClickFix-HTML`（归属 `PureRAT`）；同源后端接口 `send_telegram.php?get_command=1`（GET 取码）与 `send_telegram.php`（POST 遥测上报）；SHA-256 `21c07c68a32d37b4dfcdcf4d321e26105f7f41a079d7a6e9c66867737409a935`（文件大小 `20,176` 字节；本地样本总库路径：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/PureRAT-BookingClickFix-HTML_21c07c68a32d_21c07c68a32d37b4dfcdcf4d321e26105f7f41a079d7a6e9c66867737409a935.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/PureRAT-BookingClickFix-HTML_21c07c68a32d37b4.html`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：投诉诱饵导流与高仿 Booking.com 人机校验预检

* **行为序列与强迫交互**：
  1. 结合关联事件上下文，攻击者冒充住客发送“重复扣款”投诉信息，引导酒店或民宿运营员工打开高仿 `Booking.com` 品牌标识的假 Cloudflare 人机核验页面。
  2. 页面载入后向 `send_telegram.php?get_command=1` 发起异步请求拉取命令与 `verification_id`：若网络请求失败则弹窗提示连接错误并终止；若服务端返回 `blocked` 状态则展示区域拒绝访问提示；校验通过后经 `1,500` 毫秒加载等待与 `2,000` 毫秒旋转过渡（`step0`）显示复选框控件（`step1`）。
* **真实诱骗原话 / 界面文案**：

> **【仿 Booking.com 预检、错误与区域屏蔽界面文案】**
> * `"Checking if you are human"`（英语，网页标题：“正在检查您是否为真人”）
> * `"Checking if you are human. This may take a few seconds."`（英语，预加载提示：“正在检查您是否为真人。这可能需要几秒钟。”）
> * `"Connection error. Please try again later."`（英语，后端请求异常弹窗：“连接错误。请稍后重试。”）
> * `"Access Denied"` / `"This service is not available in your region."`（英语，区域屏蔽提示：“拒绝访问” / “此服务在您所在地区不可用。”）
> * `"Verify you are human by completing the action below."`（英语，主引导语：“请完成以下操作以验证您是真人。”）
> * `"Verifying..."` / `"I'm not a robot"`（英语，控件状态文案：“正在验证...” / “我不是机器人”）
> * `"Confidentiality"` / `"Terms and Conditions"`（英语，伪装协议链接：“保密协议” / “条款与条件”）
> * `"booking.com needs to review the security of your connection before proceeding."` / `"Platform performance and security booking"`（英语，页脚说明：“booking.com 需要在继续操作前审查您连接的安全性。” / “平台性能与安全保障 booking”）

#### 阶段 2：点击复选框静默覆写剪贴板并回传访客环境

* **行为序列与强迫交互**：
  1. 酒店员工点击 `#checkbox` 复选框后，脚本先检验命令文本是否已就绪（否则提示 `Command not available`），随后借助临时隐藏文本框将服务端下发命令写入剪贴板。
  2. 同步调用 `sendTelegramNotification()` 向 `send_telegram.php` 发送包含验证编号、域名、来源页与 `User-Agent` 的 JSON 通知，并在 `500` 毫秒后展开操作指引面板 `#verify-window`（`step2`）。
* **真实诱骗原话 / 界面文案**：

> **【点击后扩展状态与错误提示】**
> * `"Verification Steps"`（英语，步骤状态标题：“验证步骤”）
> * `"Command not available"`（英语，缺失命令时的 `alert` 提示：“命令不可用”）

#### 阶段 3：分步引导运行框执行与全局复制劫持

* **行为序列与强迫交互**：
  1. 指引窗口展示包含动态 `verification_id`（HTML 占位 `146820`）的伪确认串及 16 位十六进制 `Ray ID`，指导用户按 `Win + R`、`Ctrl + V` 与 `Enter` 执行；点击 `Verify` 后短暂切至 `step3` 成功提示并复位。
  2. 页面同时注册文档级 `copy` 事件拦截器（同时兼容标准 `e.clipboardData` 与 IE `window.clipboardData` 写入路径，并在控制台打印 `Global copy intercepted (IE), command set to clipboard` 等调试输出）以及 `contextmenu` 事件监听器（打印 `Context menu prevented` 日志）。
* **真实诱骗原话 / 界面文案**：

> **【ClickFix 运行框操作诱导文案】**
> * `"To better prove you are not a robot, please:"`（英语：“为更好地证明您不是机器人，请：”）
> * `"1. Press & hold the Windows Key + R."`（英语：“1. 按住 Windows 键 + R。”）
> * `"2. In the verification window, press Ctrl + V."`（英语：“2. 在验证窗口中按 Ctrl + V。”）
> * `"3. Press Enter on your keyboard to finish."`（英语：“3. 按键盘上的 Enter 键完成。”）
> * `"You will observe and agree:"` / `"✅ \"I am not a robot - Booking Verification ID: <动态编号，占位 146820>\""`（英语：“您将看到并同意：✅ ‘我不是机器人 – Booking 验证编号：<动态编号>’”）
> * `"Perform the steps above to finish verification."` / `"Verify"`（英语：“请执行上述步骤以完成验证。” / 按钮：“验证”）
> * `"Successfully."`（英语，完成态提示：“已成功。”）

#### 阶段 4：运行框落地 PureRAT 远控与酒店后台盗刷风险

* **行为序列与强迫交互**：
  1. 受害者将剪贴板内容粘贴至系统“运行”框回车执行后，脱离浏览器沙箱拉取后续载荷，依事件脉络与样本标签归因部署 `PureRAT` 远控木马。
  2. 攻击者借此窃取酒店后台管理会话与住客信用卡信息并实施二次欺诈；本地 `20,176` 字节 HTML 文件仅承担前端诱导与命令下发桥接，不含硬编码二阶段可执行载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **外链官方徽标与动态 PHP 接口耦合**：
  * 直接热链 Wikimedia 与 WorldVectorLogo 托管的 `Booking.com` SVG/PNG 官方徽标与 FontAwesome 图标渲染高仿页面，同时将恶意命令完全解耦至服务端 `send_telegram.php?get_command=1` 接口，避免静态源码暴露命令行特征。
* **双通道剪贴板拦截与调试信息残留**：
  * 全局 `copy` 监听回调兼容现代浏览器与旧版 IE 剪贴板 API，强制阻止默认复制并覆写内容；代码中残留 `Global copy intercepted (IE), command set to clipboard`、`Context menu prevented` 与 `Telegram notification result` 等调试输出。
* **防御判定要点**：针对“冒充商旅品牌安全校验 + 后端动态取码并劫持全局 `copy` 事件 + 诱导 `Win + R` 运行框执行”的特征链，可通过网页视觉/DOM 语义识别及时清零剪贴板并在终端阻断异常运行框派生命令。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇为基于原档案与本地实样的单包逆向分析档案；关联事件脉络参见 `wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] Booking.com I Paid Twice酒店后台住客投诉跳转ClickFix植入PureRAT.md`）
* **真实下载样本**：
  * MalwareBazaar 样本检索（SHA-256：`21c07c68a32d37b4dfcdcf4d321e26105f7f41a079d7a6e9c66867737409a935`）：[bazaar.abuse.ch/sample/21c07c68a32d37b4dfcdcf4d321e26105f7f41a079d7a6e9c66867737409a935/](https://bazaar.abuse.ch/sample/21c07c68a32d37b4dfcdcf4d321e26105f7f41a079d7a6e9c66867737409a935/)
  * 样本总库归档（原始加密归档）：[PureRAT-BookingClickFix-HTML_21c07c68a32d_21c07c68a32d37b4dfcdcf4d321e26105f7f41a079d7a6e9c66867737409a935.zip](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/PureRAT-BookingClickFix-HTML_21c07c68a32d_21c07c68a32d37b4dfcdcf4d321e26105f7f41a079d7a6e9c66867737409a935.zip)
  * 样本总库归档（解包载荷）：[PureRAT-BookingClickFix-HTML_21c07c68a32d37b4.html](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/PureRAT-BookingClickFix-HTML_21c07c68a32d37b4.html)
  * 调研语料本地路径：[21c07c68a32d37b4dfcdcf4d321e26105f7f41a079d7a6e9c66867737409a935.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/21c07c68a32d37b4/21c07c68a32d37b4dfcdcf4d321e26105f7f41a079d7a6e9c66867737409a935.html)
