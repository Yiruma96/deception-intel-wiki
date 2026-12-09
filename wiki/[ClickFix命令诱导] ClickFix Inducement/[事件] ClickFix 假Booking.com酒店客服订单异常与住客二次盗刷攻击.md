# [事件] ClickFix 假Booking.com酒店客服订单异常与住客二次盗刷攻击

* **攻击类型**：ClickFix 命令诱导 · 仿冒商旅平台行业鱼叉与剪贴板劫持（酒店账号窃取及金融欺诈）
* **活跃时间与地区**：2024-12 起至 2025-02 持续活跃（Microsoft 威胁情报于 2025-03-13 公开披露；关联团伙 Storm-1865 自 2023 年初起长期活跃；关联本地实样捕获于 2026-03 至 2026-05）· 北美、大洋洲、南亚、东南亚及欧洲（北欧、南欧、东欧、西欧）酒店与住宿业机构 · 微软公开报告未披露具体单案感染主机数与涉案金额。
* **涉事软件与样本**：
  * **仿冒品牌与平台**：`Booking.com`（仿冒通知邮件、内嵌链接 PDF 附件及半透明高仿 Booking.com 背景网页；关联本地实样引用或盗链 `Booking.com_Logo.svg.png`、`bookingcom-1.svg`、`upload[.]wikimedia[.]org/.../Booking[.]com_logo[.]svg`、`cdn[.]worldvectorlogo[.]com/logos/bookingcom-1[.]svg`）。
  * **威胁团伙与恶意家族**：`Storm-1865`；投递家族涵盖 `XWorm`、`Lumma stealer`、`VenomRAT`、`AsyncRAT`、`Danabot`、`NetSupport RAT`（关联样本另归因 `Vidar`）；离地工具 `mshta.exe`（可继续拉取 PowerShell、JavaScript 或 PE 载荷）。
  * **微软披露 C2 与哈希（SHA-256）**：XWorm C2 `92.255.57[.]155`、`185.7.214[.]54`；Danabot C2 `147.45.44[.]131`、`31.177.110[.]99`、`87.121.221[.]124`；LummaStealer C2 `176.113.115[.]170`、`176.113.115[.]225`；AsyncRAT C2 `185.149.146[.]164`；Danabot 样本 SHA-256：`01ec22c3394eb1661255d2cc646db70a66934c979c2c2d03df10127595dc76a6`、`f87600e4df299d51337d0751bcf9f07966282be0a43bfa3fd237bf50471a981e`、`0c96efbde64693bde72f18e1f87d2e2572a334e222584a1948df82e7dcfe241d`。
  * **关联本地实样与端点（3 份）**：`Booking-ClickFix-FakeCaptcha`（端点 `/l3d-kv_qScKajgzv0J9338d_hVejwkj2IigQ9JDMsPU`，SHA-256 `d4e28d5cfe20cb35af70f03deb0855247fdc388108163d1c733beb49cb849c53`）；`ClickFix-Booking-FakeCaptcha`（外联域 `gaowvdoxh[.]com`，引用 `disable-devtool` 与 Cloudflare Insights，SHA-256 `911320677000b0c063912074729644699d29981cdbb2f5e5772a962aa7128cc2`）；`ClickFix-Vidar-Booking`（`captcha.htm`，接口 `/get_captcha_text` 与 `/captcha_click`，SHA-256 `08e2c3c69cb72b54b53778ff187b6d26839157c4dfc92829ff8083a56002430b`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：旅游旺季定向投递假 Booking.com 业务通知邮件

* **行为序列与强迫交互**：
  1. 从 2024 年 12 月旅游旺季前夕起，`Storm-1865` 精准筛选北美、大洋洲、南亚/东南亚及欧洲酒店机构中日常对接 Booking.com 的前台与运营人员作为目标。
  2. 攻击者冒充 Booking.com 发送业务紧迫度极高的钓鱼邮件，内容覆盖住客差评投诉、潜在住客咨询、平台在线推广机会及账号安全核验等场景；邮件正文中直接附带钓鱼链接，或夹带内含跳转链接的 PDF 附件以绕过传统邮件网关检测。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 微软报告披露：涉案钓鱼邮件冒充 Booking.com 官方通知或潜在住客来信，声称收件人需立即处理酒店差评反馈、回应住客预订请求、查看在线推广机会或核验 Booking.com 商家账户安全，以此制造紧迫感诱导点击链接或 PDF 内嵌链接。

#### 阶段 2：半透明高仿背景叠加假安全校验并劫持剪贴板

* **行为序列与强迫交互**：
  1. 受害者点击链接后进入高仿 Booking.com 登录/后台界面，网页以半透明品牌页面为衬底（结合本地关联样本实测：部分变体直接盗链维基百科或第三方图库的官方 Booking.com 矢量徽标），前景色块则弹出模仿 Cloudflare Turnstile / reCAPTCHA 风格的「安全连接审查」与「验证您是真人」覆盖层，营造平台强制升级二次校验的虚假安全感。
  2. 当受害者按提示点击「我不是机器人」复选框时，页面立即通过隐藏表单选区或剪贴板接口写入攻击指令（部分样本同时向服务端动态接口拉取会话命令并上报 `User-Agent` 等信息），同时注册全局 `copy` 事件监听器阻断常规复制，确保剪贴板内容被强制锁定为恶意命令。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 微软报告披露：着陆页在微弱可见的仿冒 Booking.com 网页背景之上叠加假 CAPTCHA 覆盖层，向酒店员工展示「验证人类身份」的附加安全检查提示。
>
> **【关联本地 Booking 实样（`d4e28d5c` / `91132067` / `08e2c3c6`）网页界面原文】**
> * `"Checking if you are human. This may take a few seconds."`（“正在检查您是否为真人。这可能需要几秒钟。”）
> * `"booking.com needs to review the security of your connection before proceeding."`（“booking.com 需要在继续操作前审查您的连接安全性。”）
> * `"Verify you are human by completing the action below."` / `"I'm not a robot"`（“请完成以下操作以验证您是真人。” / “我不是机器人”）

#### 阶段 3：诱导快捷键打开运行框并粘贴执行 mshta 命令

* **行为序列与强迫交互**：
  1. 勾选动作触发后，验证卡片展开三步快捷键操作指导，并动态生成 6 位数字验证编号（如 `Booking Verification ID: 146820`）与随机 Ray ID，掩盖剪贴板头部隐藏的真实执行代码。
  2. 受害者按页面提示依次按下 `Win + R` 调出 Windows「运行」对话框，按下 `Ctrl + V` 粘贴并按 `Enter` 回车执行。该动作绕过浏览器安全沙箱，在微软报告案例中直接拉起系统白程序 `mshta.exe` 连接远端恶意站点下载后续脚本或可执行文件（本地关联样本 `91132067` 则在最小化终端中经变量拼接拉取 `gaowvdoxh[.]com` 载荷）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 微软报告披露：假 CAPTCHA 覆盖层指引受害者使用键盘快捷键打开 Windows「运行」窗口，并粘贴启动网页已暗中写入剪贴板的 `mshta.exe` 命令。
>
> **【关联本地 Booking 实样（`d4e28d5c` / `91132067` / `08e2c3c6`）三步运行引导原文】**
> * `"Verification Steps"` / `"To better prove you are not a robot, please:"`（“验证步骤 / 为进一步证明您不是机器人，请：”）
> * `"1. Press & hold the Windows Key + R."`（“1. 按住 Windows 键 + R。”）
> * `"2. In the verification window, press Ctrl + V."`（“2. 在验证窗口中按 Ctrl + V。”）
> * `"3. Press Enter on your keyboard to finish."`（“3. 按键盘上的 Enter 键完成。”）
> * `"You will observe and agree:"` / `✅ "I am not a robot - Booking Verification ID: 146820"`（“您将看到并同意：✅ 我不是机器人 - Booking 验证编号：146820”）

#### 阶段 4：酒店终端窃密木马落地与住客支付欺诈收割

* **行为序列与强迫交互**：
  1. `mshta.exe` 按攻击配置差异下载并运行 PowerShell、JavaScript 或 PE 载荷，最终在酒店办公终端植入 `XWorm`、`Lumma stealer`、`VenomRAT`、`AsyncRAT`、`Danabot`、`NetSupport RAT`（以及关联本地样本链路的 `Vidar`）等商品化窃密与远控木马。
  2. 恶意软件在后台提取浏览器保存的凭证、会话 Cookie 及金融支付数据；基于 `Storm-1865` 长期以旅宿与电商交易盗刷为核心的作案特征（其自 2023 年起即屡次针对 Booking.com 住客与已失陷酒店账户实施支付欺诈），攻击者借窃得的酒店后台控制权进一步向真实住客发起二次虚假付款诈骗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **动态云端下发与地理围栏隐匿（实样 `d4e28d5c` & `08e2c3c6`）**：
  * 落地 HTML 页面源码本身不硬编码最终 `mshta` 或 PowerShell 命令，而是在加载期携带 CSRF 令牌向同源动态端点（如 `/l3d-kv_...` 或 `/get_captcha_text`）实时拉取指令与校验码，并在识别屏蔽地区/非目标环境（返回 `blocked` 状态）时直接展示区域访问拒绝提示并终止交互。样本 `08e2c3c6` 源码内部还残留俄语开发者注释，记录令牌提取与复制拦截逻辑。
* **全局复制劫持与反调试干扰（实样 `91132067` & `08e2c3c6`）**：
  * 前端除绑定复选框与复制按钮点击逻辑外，还注册全局文档级 `copy` 事件监听器阻止默认复制行为并强制覆写剪贴板，同时禁用 `contextmenu` 右键菜单或引入公开反调试脚本 `disable-devtool`（检测到开发者工具即强制重定向清空页面），结合维基百科官方 SVG 徽标热链降低静态资产异常度。
* **防御缓解要点**：建议从「邮件安全链路、终端执行限制、账号访问加固」三类父类控制收敛风险：在邮件网关启用基于点击时复检的安全链接机制并对伪冒 Booking.com 域及含外链 PDF 告警；在酒店办公终端限制 `mshta.exe` 与混淆脚本拉起外连进程，同时审计浏览器剪切板覆写与 `RunMRU` 异常启动记录；针对 Booking.com 等商家后台全面强制启用抗钓鱼多因素认证（MFA）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Phishing campaign impersonates Booking.com, delivers a suite of credential-stealing malware - Microsoft](https://www.microsoft.com/en-us/security/blog/2025/03/13/phishing-campaign-impersonates-booking-com-delivers-a-suite-of-credential-stealing-malware)
* **真实下载样本**：
  * MalwareBazaar（`Booking-ClickFix-FakeCaptcha`，SHA-256：`d4e28d5cfe20cb35af70f03deb0855247fdc388108163d1c733beb49cb849c53`）：[bazaar.abuse.ch/sample/d4e28d5cfe20cb35af70f03deb0855247fdc388108163d1c733beb49cb849c53/](https://bazaar.abuse.ch/sample/d4e28d5cfe20cb35af70f03deb0855247fdc388108163d1c733beb49cb849c53/) | 本地总库：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/Booking-ClickFix-FakeCaptcha_d4e28d5cfe20_d4e28d5cfe20cb35af70f03deb0855247fdc388108163d1c733beb49cb849c53.zip`、`payloads/Booking-ClickFix-FakeCaptcha_d4e28d5cfe20cb35.html` | 解析档案：`wiki/[ClickFix命令诱导] ClickFix Inducement/[sample] ClickFix_202603_Booking_FakeCaptcha_DynamicServerCmd_d4e28d5c.md`
  * 本地实样（`ClickFix-Booking-FakeCaptcha`，SHA-256：`911320677000b0c063912074729644699d29981cdbb2f5e5772a962aa7128cc2`）：本地总库 `样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/ClickFix-Booking-FakeCaptcha_911320677000_911320677000b0c063912074729644699d29981cdbb2f5e5772a962aa7128cc2.zip`、`payloads/ClickFix-Booking-FakeCaptcha_911320677000b0c0.html` | 解析档案：`wiki/[ClickFix命令诱导] ClickFix Inducement/[sample] ClickFix_Booking_2026Mar_WikimediaSVGHotlink_Gaowvdoxh_91132067.md`
  * 本地实样（`ClickFix-Vidar-Booking` `captcha.htm`，SHA-256：`08e2c3c69cb72b54b53778ff187b6d26839157c4dfc92829ff8083a56002430b`）：本地总库 `样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/ClickFix-Vidar-Booking_08e2c3c69cb7_08e2c3c69cb72b54b53778ff187b6d26839157c4dfc92829ff8083a56002430b.zip`、`payloads/ClickFix-Vidar-Booking_08e2c3c69cb72b54.htm` | 解析档案：`wiki/[ClickFix命令诱导] ClickFix Inducement/[sample] ClickFix_Vidar_2026May_BookingCopyEventHijack_08e2c3c6.md`
