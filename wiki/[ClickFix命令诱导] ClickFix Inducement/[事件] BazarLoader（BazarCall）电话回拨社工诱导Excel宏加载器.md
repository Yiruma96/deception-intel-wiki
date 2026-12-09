# [事件] BazarLoader（BazarCall）电话回拨社工诱导Excel宏加载器

* **攻击类型**：电话回拨钓鱼（Callback Phishing / BazarCall）/ 语音引导启用恶意 Office 宏
* **活跃时间与地区**：2021 年 2 月初起披露（2021 年 3–4 月密集观测，技术模式延续至 2024 年）· 主要针对北美与欧洲企业用户（Windows）· 定量指标：Unit 42 于 2021 年 3–4 月关联样本库中统计到 96 个来自仿冒退订页的恶意 Excel 表格、11 个 BazarLoader DLL 与 24 个 BazarLoader EXE；测试人员在 5 次独立拨打客服热线时均接入不同接线员（2 名女性、3 名男性），诱饵邮件内的客服电话至少每日轮换一次，单日可出现 2 个及以上号码。
* **涉事软件与样本**：恶意家族为 BazarLoader（BazaLoader）与重定向网关 Campo Loader；常联动投递 Cobalt Strike、Anchor 及 Ryuk 勒索软件；涉诈发件身份与仿冒品牌包括 `Paradise Books`（发件人 `Nicholas Wheeler <sender@naparniki[.]com>`、回复邮箱 `bounce@naparniki[.]com`、虚拟地址 `8238 E Century Blvd #399, Los Angeles, CA 90010`、客服电话 `+1 816 307 4271`）及仿冒退订网站 `https://worldbooks[.]us`；Campo Loader 网关及载荷托管域包括 `whynt[.]xyz`、`veso2[.]xyz`、`about2[.]xyz`、`basket2[.]xyz`、`dance4[.]xyz`、`glass3[.]xyz`、`idea5[.]xyz`、`keep2[.]xyz`、被入侵站点 `admin.yougleeindia[.]in` 与 `carsidecor[.]com`；2021-04-14 实测关键文件与 SHA-256 哈希：`subscription 16184...xlsb`（恶意表格，`db53f42e13d2685bd34dbc5c79fad637c9344e72e210ca05504420874e98c2a6`）、`130486.xlsb` / `130486.dot`（`C:\Users\Public\` 释放的 Base64 文本，`2632c0cc222a6d436b50a418605a7bd4fa8f363ab8d93d10b831cdb28a2ac1bc`）、`130486.pgj`（解码落地 DLL，`f3b5cf1e40aed4567a8996cf107285907d432b4bc8cc3d0b46aae628813d82d4`）及保存至 `C:\ProgramData\` 的 `hah5.exe`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：“试用期即将扣费”无链无附件邮件诱导主动回拨

* **行为序列与强迫交互**：
  1. **零技术载荷投递绕过网关检测**：2021 年 4 月 14 日实测案例中，攻击者向目标发送一封不含任何 URL 链接或恶意附件的普通文本邮件（`Paradise Books` 账户高级试用期到期通知），彻底规避邮件网关的附件沙箱与 URL 信誉过滤。
  2. **绑定个人标识制造扣款紧迫感**：邮件主题与正文首行嵌入一个 12 位编号（如 `#040*********`，后 9 位直接与收件人邮箱绑定），声称高级试用即将结束且即将从其个人银行卡自动扣费续订，仅在文末留下一串每日更换的客服电话 `+1 816 307 4271` 诱使收件人主动致电查询。
* **真实诱骗原话 / 界面文案**：

> **【试用期到期扣费催拨诱饵邮件原文（Unit 42，2021-04-14）】**
> * `"Your premium trial is coming to an end. But, the banking card you've mentioned in your existing profile will likely be used to extend your subscription."`（您的高级试用期即将结束。您现有个人资料中登记的银行卡很可能会被用于自动续订该订阅服务。）
> * `"Want to know more regarding your premium, and still have some other questions? Here is how you can contact our Support service +1 816 307 4271"`（想了解更多高级会员信息或仍有其他疑问？可通过以下方式联系我们的客服支持：+1 816 307 4271）

![阶段 1 实景（报告原图）：2021-04-14 捕获的无附件无链接 BazarCall 试用续费通知钓鱼邮件截图](../assets/report_screenshots/p4_cf/unit42-paloaltonetworks--cdd54bf1ff_34128df0.png)

---

#### 阶段 2：真人呼叫中心语音引导访问仿冒网站与输入订阅号

* **行为序列与强迫交互**：
  1. **核对编号并虚构冒名开户**：受害者致电客服中心后，非母语英语接线员按标准化话术礼貌询问邮件中的订阅编号，随即假装查询后台并播放等待音乐，随后声称“该账户由一位名为 John Edwards 的人开通，但绑定的是您的邮箱前缀”，进一步打消“发错邮件”的疑虑并强化退订必要性。
  2. **电话口述字母拼写引导上钩**：接线员逐字母拼读诱导受害者在浏览器输入仿冒域名 `worldbooks[.]us`（界面宣称支持免 USB 线直连 iOS/Android 下载电子书），引导其依次点击顶部 `SUBSCRIBE` 按钮、找到下方 `Do you want to unsubscribe?` 入口并填入前述订阅编号以生成“退订确认文件”。
* **真实诱骗原话 / 界面文案**：

> **【真人客服中心语音引导实录（Unit 42，2021-04-14）】**
> * `"Okay. It seems this account was opened by John Edwards, but your email starts with [victim's first name]."`（好的。看起来该账户是由 John Edwards 开通的，但绑定的是以您名字开头的邮箱。）
> * `"Okay, sir. You'll need to cancel the subscription. So what you need to do is go to worldbooks dot US."`（好的先生。您需要取消该订阅，请现在打开 worldbooks 点 US 网站。）
> * `"No problem. We can just cancel the subscription. What you need is your subscriber number that you told me earlier."`（没问题，我们可以直接为您取消。您只需提供刚才告诉我的订阅编号即可。）
> * `"When you click on that, you should be able to see unsubscribe."` / `"And then you enter the subscription number."`（点击该按钮后就能看到退订选项……然后输入您的订阅编号。）

![阶段 2 实景（报告原图）：客服引导受害者访问的仿冒网站 worldbooks 首页截图](../assets/report_screenshots/p4_cf/unit42-paloaltonetworks--cdd54bf1ff_6caba17f.png)

---

#### 阶段 3：以“获取退订确认码”语音强迫启用 Excel 宏内容

* **行为序列与强迫交互**：
  1. **下发 `.xlsb` 恶意电子表格**：输入订阅号后，网页触发下载名为 `subscription 16184...xlsb` 的 Excel 二进制工作簿。当受害者询问是否保存或打开时，接线员强调文件内包含防止后续扣款的“重要确认码（confirmation code）”，要求立即打开查看。
  2. **在线语音指挥绕过 Office 受保护视图**：Excel 打开后触发受保护视图提示（`This document is protected. Previewing is not available for protected documents`），接线员随即在电话中实时口头指令受害者点击“启用编辑”与“启用内容（Enable Content）”，完成宏代码执行授权。
* **真实诱骗原话 / 界面文案**：

> **【接线员诱导打开表格并启用宏的实时对话原话（Unit 42，2021-04-14）】**
> * `"That is the confirmation document. That's where you have your confirmation code."`（那就是确认文档，里面有您的确认码。）
> * `"You can open it, if you need the confirmation. The confirmation code is important. In case anything happens, you can call us and give us the confirmation code."`（如果您需要确认凭证就可以打开它。确认码非常重要，万一出现扣费问题，您随时致电并提供该确认码即可解决。）
> * `"Click editing and enable content."`（点击“启用编辑”和“启用内容”。）

---

#### 阶段 4：话术闭环拖延安抚与 BazarLoader 后门及勒索链落地

* **行为序列与强迫交互**：
  1. **界面切换伪装表单并话术拖延收尾**：启用宏后，Excel 标题栏文件名发生变化，界面随即切换为一页要求填写公司名称、姓名与出生日期的空白表单，而用户找不到所谓“确认码”。接线员借口“联系 IT 部门核实”，播放约 1 分钟等待音乐后谎称“服务器故障导致页面未显示，但退订已在后台成功完成”，并口头拼读一个 7 位字母数字“确认码”让受害者安心挂断电话。
  2. **多阶段加载器直通勒索入口**：在通话收尾的同时，Excel 宏在后台静默释放并加载 BazarLoader DLL，经由 Campo Loader 网关（`/campo/...`）拉取 BazarLoader 可执行程序并通过 HTTPS 建立 C2 后门通道，随后用于内网侦察、数据外传以及投递 Cobalt Strike、Anchor 或 Ryuk 等勒索软件。
* **真实诱骗原话 / 界面文案**：

> **【电话收尾“假取消成功”话术原话（Unit 42，2021-04-14）】**
> * `"Just hold on and let me check with the department of IT."`（请稍等，我向 IT 部门核实一下。）
> * `"I've checked with the IT department, and they are saying that the cancellation went through correctly. We are just having an issue with our servers, but the cancellation went through successfully."`（我已和 IT 部门确认，取消流程已正确生效。只是我们的服务器目前出了点小故障，但您的订阅确实已成功取消。）
> * `"So nothing will be charged to your account. And they've given me a code on their end. Can I read it to you?"` / `"In case of any problem, you can just call back and give us that code. We will be able to resolve any issue."`（您的账户不会被扣费。他们刚刚给了我一个后台确认码，我念给您记一下？若有任何问题，凭此码回电即可随时处理。）

![阶段 4 实景（报告原图）：Unit 42 还原的 BazarCall 电话回拨至 BazarLoader 全链路流程图](../assets/report_screenshots/p4_cf/unit42-paloaltonetworks--cdd54bf1ff_c0d32da1.png)

---

### 真实样本静态逆向与代码对抗特征

* **“零附件邮箱绕过 + 真人同步语音指挥”双层社工结构**：邮件仅承载虚构账单编号与短周期轮换电话号码，将恶意链接分发与宏启用交互完全剥离出邮件正文，在人工电话交互中消除受害者面对 Office 安全警告时的迟疑。
* **Excel 宏多阶段白利用加载架构（2021-04-14 取证样本）**：
  * **同源同哈希冗余释放与障眼法扩展名**：启用宏后在 `C:\Users\Public\` 目录下批量创建同名但不同后缀的三件套文件（如 `130486.xlsb`、`130486.dot` 与 `130486.pgj`），其中前两个文件共享完全相同的 SHA-256 哈希且实质均为编码后的 ASCII Base64 文本（故意借 `.xlsb` 扩展名混充表格），宏随后调用 Windows 原生 `certutil` 解码能力将其还原为 `.pgj` 后缀的 BazarLoader DLL，并经 `rundll32` 显式调用导出函数 `DF1` 加载执行。
  * **Campo Loader 重定向网关解耦**：初始 DLL 不直接硬编码最终木马源站，而是首先请求形如 `hxxp://<domain>/campo/<slug>` 的 Campo Loader 中转接口获取跳转目标，再从动态更换的站点（`.xyz` 域名或被黑 WordPress 上传目录）拉取 BazarLoader EXE 落地于 `C:\ProgramData\`，增强载荷基础设施抗封锁弹性。
* **防御与检测要点（原则性缓解）**：
  * **策略阻断高风险文档行为**：通过组策略或端点安全策略默认禁用来自互联网区域（Mark-of-the-Web）的 Office 宏执行，并对员工开展针对“未曾订购服务的天价/自动续费回拨热线”话术识别培训。
  * **进程树与落盘异常检测**：在终端侧重点告警 `EXCEL.EXE` 异常派生 `cmd.exe`、`certutil.exe`（Base64 解码动作）或 `rundll32.exe` 加载位于 `%PUBLIC%` 目录下的非标准扩展名（如 `.pgj`）动态链接库，同时阻断从公共可写目录或 `%PROGRAMDATA%` 新生未知可执行程序的外连。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [BazarLoader / BazarCall Malware Analysis - Unit 42](https://unit42.paloaltonetworks.com/bazarloader-malware)
