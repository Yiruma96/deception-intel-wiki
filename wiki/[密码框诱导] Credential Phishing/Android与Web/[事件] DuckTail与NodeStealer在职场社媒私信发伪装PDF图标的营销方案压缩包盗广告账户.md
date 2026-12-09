# [事件] DuckTail与NodeStealer在职场社媒私信发伪装PDF图标的营销方案压缩包盗广告账户

* **攻击类型**：高危权限诱导 · 跨平台职场社媒私信（LinkedIn）/ 公共社交帖（Facebook）诱导解压与双击伪装 PDF 图标的 `.lnk` 快捷方式 / 未签名 Nuitka 可执行文件窃取浏览器 Cookie 与 Meta Business 商务广告账户案
* **活跃时间与地区**：DuckTail 自 2022 年 7 月起活跃并在 2023 年 4–7 月持续通过职场社媒演进投放 HawkEyes 加载器；NodeStealer 早期样本编译于 2022 年 7 月并于 2023 年 1 月被 Meta 发现，Python 改写的 NodeStealer 2.0 变体活动始于 2022 年 12 月下旬（Unit 42 与 eSentire 分别于 2023 年 7–8 月披露） · 面向全球数字营销、广告投放团队与企业账号管理者（两家族均由 Meta 怀疑源自越南背景威胁行为者） · 具体受影响总量未全量公布，Unit 42 披露逾 40 个 `Word.exe` 与 70 余个 `MicrosofOffice.exe` 变体 SHA-256 样本，eSentire 披露至少 10 余个 `.lnk`/加载器 MD5 样本与多起 2023 年 4–7 月客户实网命中案例
* **涉事软件与样本**：
  * **恶意家族**：DuckTail（联合 HawkEyes .NET 加载器）、NodeStealer 2.0（Python 编写、Nuitka 编译为 Windows 可执行文件的 Variant #1 与 Variant #2）
  * **诱饵载荷与伪装文件名**：
    * NodeStealer 2.0 诱饵压缩包：`Free 1,000 professional Excel templates.rar`（SHA-256：`1a4e8bcf7dc4ad7215957210c8e047f552b45a70daf3d623436940979c38f94c`、`92657c3a108bbedc6f05b4af0a174e99a58e51e69c15c707d9c9cc63cdf1b4ea`、`fed5ea7840461984fa40784d84ed1a0961cbf48b03d8b79c522286bf6e220922`）
    * NodeStealer 2.0 可执行体：Variant #1 `Word.exe`（Product 名 `Peguis`，版本 `1.2.28.0`，代表哈希 `001f9d34e694a3d6e301a4e660f2d96bc5d6aa6898f34d441886c6f9160d9e48`）；Variant #2 `MicrosofOffice.exe`（Product 名 `Microsoft Coporation`，代表哈希 `3ab41e160854a686baf56e5032b933778663c37e03d148d3bf669a6c3228f6da`）
    * NodeStealer 下游投递压缩包与恶意软件：`bat.zip`（`1f093f818d2d3bd146c34d10bdb9de0a33931d3586f0bb942f881052a20114f9`，含禁用 Defender 的 `ToggleDefender` 批处理）、`ratkyc.zip`（`14000dc5c64ad50e534739afa86ce37c30b04a8aba48feb0f645b0a74b545744`，含 BitRAT `COM Surrogate.exe`、hVNC RAT `Antimalware Service Executable.exe`、XWorm `Host Process for Windows Tasks.exe`）
    * DuckTail 加密压缩包与伪装 PDF `.lnk`：`PASSION FACEBOOK ADS SPECIALIST - JOB DETAILS.rar`、内含 `SPECIALIST_AGENCY_JOB-DETAILS_FOR_JULY_INTERVIEW_2023.pdf.lnk.lnk`（2023-07-12）、`PASSION FACEBOOK ADS SPECIALIST - JOB DETAILS.pdf.lnk`（2023-07-05）、`BRANDSTYLE FACEBOOK ADS SPECIALIST - JOB DETAILS.pdf.lnk`（2023-07-04）、`JD MARKETING FLIGHTPATH.pdf.lnk`（2023-07-04）、`AthletikanAU_Makerting_ Plan_2023.pdf.lnk`（2023-06-09）、`Details of Project Marketing Plan.lnk`（2023-04-21）
    * DuckTail & HawkEyes 哈希（MD5）：恶意快捷方式 `42673cf1b1f567fc253faeacd2aa735f` 等 10 个样本；HawkEyes 一阶段加载器 `83ecbfdfa31f9934338a0f5b5edfdcfa`；DuckTail 二阶段 .NET 载荷 `DCAF0652E1602ECAEDAB32F078C993C9`
  * **外联域名、API 与 Telegram C2**：`impressiondigitals[.]agency`（DuckTail/HawkEyes 下载站）、`hxxps://tinyurl[.]com/batkyc` → `hxxp://adgowin66[.]site/ratkyc/4/bat.zip`、`hxxps://tinyurl[.]com/ratkyc2` → `hxxp://adgowin66[.]site/ratkyc/4/ratkyc.zip`、Telegram Bot `hxxps://api[.]telegram[.]org/bot6335344897:AAEtQ0t_5DOwFvdUwdvpybdn5a4vHpEegu8/sendDocument`（及 `/getUpdates`）、越南代购邮箱 API `hotmailbox[.]me` 与 `dongvanfb[.]net`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：职场社媒私信与公共主页帖定向猎手引流

* **行为序列与强迫交互**：
  1. **DuckTail 职场私信猎头路线（eSentire 2023 年 7 月实战案例）**：攻击者先在 LinkedIn 上主动搜寻负责企业广告投放与营销业务的专员；在其中一起真实事件中，攻击者控制一个已被盗用的 LinkedIn 账号向目标营销专员发送私信，以某大型连锁酒店的自由职业兼职广告项目为诱饵展开对话，经来回沟通取得信任。
  2. **NodeStealer 2.0 商业工具公开帖路线（Unit 42 2022 年 12 月 26 日样本）**：攻击者利用多个 Facebook 专页及账号（如 `Rational Media Group`）发布商业办公模板推广帖文，附带短链指向托管在公共云盘（如 Google Drive）的下载链接，规避企业邮件网关扫描。
* **真实诱骗原话 / 界面文案**：

> **【NodeStealer Facebook 主页钓鱼帖原文（Rational Media Group，2022-12-26）】**
> * `"Free 60 Day 1,000 professional Excel templates"`（60 天免费领取 1,000 份专业 Excel 模板）
> * `"Ultimate Monthly Budget Spreadsheet Template for Google Sheets, Financial Planner Dashboard, Budget Template, Spending Tracker, Debt Tracker"`（适用于 Google Sheets 的终极月度预算电子表格模板、财务规划仪表板、预算模板、支出追踪表、债务追踪表）
> * `"Dowload : https://tinyurl.com/[已打码]"` / 云盘预览卡片：`"DRIVE.GOOGLE.COM | Free 1,000 professional Excel templates [Download]"`

> **【原文转述话术（DuckTail LinkedIn 私信引流）】**
> * 攻击者借被盗的 LinkedIn 账号联系目标营销专员，就某大型连锁酒店（a major hotel chain）的自由职业广告投放合作进行磋商，在多轮寒暄沟通后抛出岗位详情与项目方案文件。

![阶段 1 实景（报告原图）：Facebook 钓鱼帖冒充 Rational Media Group 发布免费 Excel 模板下载诱饵](../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--039be7ffee_7625f045.png)

#### 阶段 2：投递加密压缩包与云盘链接绕过网关检测

* **行为序列与强迫交互**：
  1. 在 DuckTail 案例中，经过多轮私信交谈后，攻击者向受害者发送一个带有解压密码保护的 `.rar` 压缩包（例如 `PASSION FACEBOOK ADS SPECIALIST - JOB DETAILS.rar`）并提供解压口令。
  2. 在 NodeStealer 2.0 案例中，受害者点击云盘下载按钮后，浏览器直接将 `Free 1,000 professional Excel templates.rar` 或 `.zip` 压缩包落盘至本地。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：压缩包内伪装 PDF 图标诱导双击与前台真文档掩护

* **行为序列与强迫交互**：
  1. 受害者在本地输入密码解压压缩包后，目录内往往混放多张正常的 PNG 宣传海报图片（起视觉掩护作用），以及一个在 Windows 资源管理器默认隐藏已知扩展名状态下呈现为 PDF 文档图标（实际为 `.lnk` 快捷方式）的文件（如 `PASSION FACEBOOK ADS SPECIALIST - JOB DETAILS.pdf.lnk` 或双扩展名 `...pdf.lnk.lnk`）；在 NodeStealer 2.0 中则直接内含无签名但伪装文档或微软组件名称的可执行文件 `Word.exe` / `MicrosofOffice.exe`。
  2. 受害者双击运行看似岗位说明 PDF 的 `.lnk` 快捷方式后，快捷方式在隐藏窗口中静默执行经过字符串替换混淆的 PowerShell 命令，从 `impressiondigitals[.]agency/files2/` 下载两份文件：真诱饵 PDF（`PASSION FACEBOOK ADS SPECIALIST - JOB DETAILS.lnk`，实际将虚假招聘 PDF 写入磁盘替换原 `.lnk` 并自动在前台弹出展示——一份看似正规的「Facebook Ads Specialist」职位说明，用以消除受害者戒心）以及后台加载器 `LViS Store Marketing.lnk`（HawkEyes 无签名 `.NET` 可执行文件）。
  3. 若运行的是 NodeStealer 2.0 Variant #1（`Word.exe`），恶意程序还会通过 `FodHelper` UAC 绕过技术提权并触发 PowerShell 下载追加载荷，甚至直接拉起图形化 Windows Defender 设置界面执行自动化点击关闭实时防护。
* **真实诱骗原话 / 界面文案**：

> **【文件元数据与前台诱饵文档特征】**
> * 伪装文档图标诱饵文件名示例：`SPECIALIST_AGENCY_JOB-DETAILS_FOR_JULY_INTERVIEW_2023.pdf.lnk.lnk`、`PASSION FACEBOOK ADS SPECIALIST - JOB DETAILS.pdf.lnk`、`BRANDSTYLE FACEBOOK ADS SPECIALIST - JOB DETAILS.pdf.lnk`、`JD MARKETING FLIGHTPATH.pdf.lnk`
> * NodeStealer 可执行文件伪装元数据：`Word.exe`（Product 字段：`Peguis`，File Version：`1.2.28.0`）；`MicrosofOffice.exe`（Product 字段拼写错误为：`Microsoft Coporation`）

![阶段 3 实景（报告原图）：NodeStealer 2.0 变体 Word.exe 未签名文件属性与伪装元数据](../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--039be7ffee_a7013644.png)

#### 阶段 4：窃取浏览器凭据、MetaMask 钱包并全权接管 Facebook 商务广告账户

* **行为序列与强迫交互**：
  1. **DuckTail + HawkEyes 链**：HawkEyes 加载器通过反调试/反沙箱检查后，从资源 `HawkEyes.Res1` 解压二阶段 DuckTail `.NET` 载荷并添加随机字节落盘至用户「文档」文件夹运行。DuckTail 通过 WMI 与无头 Chrome（访问 `whatismybrowser[.]com` 与 `ip-api[.]com`）及注册表收集系统与浏览器指纹（用于后续模拟受害者环境躲避 Facebook 异地风控），随后解密本地浏览器 Cookie、保存的信用卡、书签及登录口令，打包加密 zip 经 Telegram Bot `sendDocument` 外传；紧接着向受害者本机发起的 Facebook API 请求，从 Telegram Bot `getUpdates` 轮询获取攻击者批量生成并定时轮换的邮箱地址，将其添加至被害企业的 Facebook Business 账户并生成注册邀请链接完成权限接管。
  2. **NodeStealer 2.0 链**：启动后率先携带本地窃取的浏览器 Cookie（覆盖 Chrome、Edge、Cốc Cốc、Brave 与 Firefox）访问 `https://business.facebook.com/ads/ad_limits/`，在响应头中正则截取以 `EAA` 开头的 `accessToken` 与 `userID`，调用 `graph.facebook.com/v14.0/` 与 `AdsLWIDescribeCustomersContainer.react` 模块窃取粉丝数、认证状态、账户信用余额、是否预付费及自定义受众客户数据；同时搜刮 Chrome/Cốc Cốc/Brave 中扩展 ID 为 `nkbihfbeogaeaoehlefnkodbefgpgknn` 的 MetaMask 以太坊钱包凭证并经 Telegram 外传。
  3. **Variant #2 静默夺号**：NodeStealer Variant #2 内置已充值的 API Key，自动向越南接码/邮箱购买站点 `hotmailbox[.]me`（失败则回退 `dongvanfb[.]net`）购买临时 Hotmail 邮箱，随后向 `https://www.facebook[.]com/add_contactpoint/dialog/submit/` 提交新增联系邮箱请求（利用无需校验原密码的接口特性），再请求 `https://getcode.hotmailbox[.]me` 收取 Facebook 邮箱验证码完成绑定校验，彻底将受害者账户绑定邮箱替换为攻击者掌控的邮箱，同时内置邮件解析函数监控/拦截 Facebook 发给原主人的安全变更告警邮件。
  4. **商业变现**：接管企业 Meta Business 商务广告账号后，攻击者将账户用于搭建高仿商业主页欺诈消费者，或直接盗刷企业广告预算推广高溢价白牌商品。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：NodeStealer 2.0 窃取 Facebook 商业账户 Access Token 并调用 Graph API 收集广告数据代码片段](../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--039be7ffee_e2efa8f8.png)

---

### 真实样本静态逆向与代码对抗特征

* **NodeStealer 2.0（Nuitka 编译 Python 窃密木马）关键代码与对抗**：
  * **Graph API 凭证与广告信息提取**：请求 `https://business.facebook.com/ads/ad_limits/` 后以 `result.split('accessToken\':\'EAA')` 提取访问令牌，进而请求 `https://graph.facebook.com/v14.0/<userID>/managed_actors_for_ad_limits`（含 `ads_volume`、`ads_running_or_in_review_count`、`future_limit_on_ads_running_or_in_review`）及 `https://www.facebook.com/ajax/bootloader-endpoint/?modules=AdsLWIDescribeCustomersContainer.react`。
  * **Variant #1 提权、关闭 Defender 与持久化**：利用 `FodHelper` UAC 绕过向 `HKCU\Software\Classes\ms-settings\shell\open\command` 写入混淆 PowerShell 命令（`powershell.exe -w h -NoP -NonI -Exec Bypass -enc ...`）下载 `bat.zip` 与 `ratkyc.zip`，将 `Word.exe`、`BitRAT`（`COM Surrogate.exe`）、`hVNC`（`Antimalware Service Executable.exe`）与 `XWorm`（`Host Process for Windows Tasks.exe`）写入注册表 Run 键持久化，并结合 `ToggleDefender` 批处理与 GUI 模拟点击关闭 Windows Defender。
  * **Variant #2 静默夺号与反分析**：调用 `https://api.hotmailbox[.]me/mail/buy?apikey=<redacted>&mailcode=HOTMAIL&quantity=1` 及 `https://api.dongvanfb[.]net/user/buy?apikey=<redacted>&account_type=1&quality=1` 自动购号；向 `https://www.facebook[.]com/add_contactpoint/dialog/submit/` 无密码变更联系邮箱；内建进程黑名单检查虚拟机与分析工具进程，命中即自毁退出；代码中残留越南语变量名（如 `TongChiTieu`、`ThoiGianCheck`）及专门针对越南本土浏览器 Cốc Cốc 的窃取逻辑。
* **DuckTail & HawkEyes 加载器对抗特征**：
  * **快捷方式（`.lnk`）元数据痕迹**：ExifTool 检出多个样本共享 Machine ID `desktop-oalig8v` 与卷序列号 `7838-8B0E`，内置字符串替换混淆的 PowerShell 下载并替换自身为真诱饵 PDF。
  * **HawkEyes 内存释放与反调试**：`.NET` 一阶段加载器探测常见调试工具、运行进程数量与沙箱属性；通过检查后解压资源 `HawkEyes.Res1`，追加随机字节改变文件哈希并在文档目录以 50–100 随机数命名落盘启动；具备启动目录与注册表持久化模块。
  * **DuckTail 内存双层编码与环境仿真**：二阶段 `.NET` 主体对敏感目标字符串采取明文、单层 Base64 及双层 Base64 编码存储于内存；读取 `HKEY_LOCAL_MACHINE\Software\WOW6432Node\Clients\StartMenuInternet` 与公网指纹辅助绕过风控，Telegram Bot C2 无需额外鉴权即可拉取 `/getUpdates` 下发的轮换接管邮箱。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Unit 42: NodeStealer 2.0 Targets Facebook Business Accounts](https://unit42.paloaltonetworks.com/nodestealer-2-targets-facebook-business)
  * [eSentire: Delivery of DuckTail Payloads Masquerading as Job PDFs](https://www.esentire.com/blog/ducktail-and-hawkeyes)
