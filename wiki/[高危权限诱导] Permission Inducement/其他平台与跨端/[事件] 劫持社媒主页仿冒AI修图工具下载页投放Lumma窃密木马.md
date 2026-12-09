# [事件] 劫持社媒主页仿冒AI修图工具下载页投放Lumma窃密木马

* **攻击类型**：高危权限诱导 · 社交主页钓鱼接管 + 恶意广告（Malvertising）诱导安装合法远程运维工具（RMM）投放窃密木马
* **活跃时间与地区**：2024 年 8 月（Trend Micro 2024 年 8 月 1 日披露）· 全球范围 · 定量指标：仿冒下载页前端统计变量 `download_count` 记录约 16,000 次 Windows 版点击与 1,200 次 macOS 版点击（macOS 按钮仅跳转 `apple.com` 无载荷）
* **涉事软件与样本**：
  * **仿冒对象**：热门 AI 摄影修图软件 `Evoto` 及摄影类 Facebook 专页
  * **社媒钓鱼载体**：空壳发信账号（如 `Carolynn Swanger` / `@Carolynn.Swanger.0972572`）、聚合外链页（`linkup.top`、`bio.link`、`s.id`、`linkbio.co`）、Facebook 开放重定向接口（`https://www.facebook.com/l.php...`）
  * **滥用合法远控工具**：ITarian 终端管理软件（攻击者注册免费子域 `itstrq`，安装包命名模式 `em_<token>_installer.msi`，配置解析接口 `https://mdmsupport.comodo.com/enroll/resolve/token/<token>`）
  * **最终恶意载荷与壳**：Lumma Stealer（经 `PackLab Crypter` 加密加壳；下发阶段使用自定义 UA `Magic Browser`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社媒专页违规投诉钓鱼与管理员账号接管

* **行为序列与强迫交互**：
  1. 攻击者使用无内容的空壳账号（随机姓名加数字后缀，如 `Carolynn Swanger`）向摄影类 Facebook 专页管理员发送伪造的「Meta 支持中心」违规警告消息。
  2. 消息附带钓鱼链接（常经 `linkup.top`、`bio.link`、`s.id`、`linkbio.co` 等个人外链页中转，或滥用 Facebook `l.php` 开放重定向增强可信度），引导点击验证入口。
  3. 跳转至多步仿冒账号保护申诉页，分步诱导管理员提交手机号、电子邮箱、出生日期与账号密码，从而窃取管理员身份并接管目标专页。
* **真实诱骗原话 / 界面文案**：

> **【Facebook 违规警告钓鱼消息（报告截图原话）】**
> * `"Notice From Meta Support Center: We have received multiple reports that your business account has violated the terms of service and community guidelines. 1. Using false names/images of others. 2. Sharing content that puts other users at risk. 3. Multiple advertisements that are unauthorized or in violation of Meta's policies. 4. Using tricks to bypass Meta's ad verification system."`（来自 Meta 支持中心的通知：我们收到多起举报称您的商业账号违反服务条款与社区准则：1. 冒用他人姓名/图像；2. 分享危及其他用户的内容；3. 发布多条未授权或违规广告；4. 使用手段绕过 Meta 广告验证系统。）
> * `"To prevent your account from being permanently deleted, we recommend completing these steps within a few minutes. Please review and submit your complaint here : https://www.facebook.com/l.php... You have 24 hours to file an objection to our decision. If this deadline is missed, your account will be permanently disabled."`（为防止您的账号被永久删除，建议在几分钟内完成以下步骤。请在此核对并提交申诉……您有 24 小时对此决定提出异议，逾期账号将被永久停用。）
>
> **【聚合外链页按钮文案】**
> * `"Verify Your Information Here"`（点击此处验证您的信息）

![阶段 1 实景（报告原图）：Trend Micro 披露的社媒专页劫持至 Lumma 窃密完整攻击链示意图](../../assets/report_screenshots/p1_perm/www-trendmicro-com-e97bf5119f_f1fe14cc.png)

![阶段 1 实景（报告原图）：伪装 Meta 支持中心发出的商业账号 24 小时限期停用投诉钓鱼私信](../../assets/report_screenshots/p1_perm/www-trendmicro-com-e97bf5119f_bbdff402.png)

![阶段 1 实景（报告原图）：用于群发钓鱼投诉的空壳账号 Carolynn Swanger 主页界面](../../assets/report_screenshots/p1_perm/www-trendmicro-com-e97bf5119f_f85df262.png)

#### 阶段 2：篡改被盗主页身份与付费广告精准引流

* **行为序列与强迫交互**：
  1. 攻击者接管摄影类 Facebook 专页后，篡改主页名称与视觉包装以仿冒合法 AI 修图软件 `Evoto` 官方账号。
  2. 通过多个被盗专页发布推广帖，并投放 Facebook 付费广告（Malvertising）扩大触达，将普通摄影与设计受众引流至高度仿冒 `Evoto` 的虚假官网。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 多条付费广告以推广 `Evoto` AI 照片编辑器为名，吸引潜在用户点击外链访问仿冒官网下载安装包。

#### 阶段 3：高仿下载页诱导安装伪装的合法远控 MSI 包

* **行为序列与强迫交互**：
  1. 仿冒网站高度还原正版 `Evoto` 官网外观与下载区，诱导 Windows 受害者点击下载桌面安装包（报告统计 Windows 点击约 16,000 次；macOS 入口约 1,200 次但仅重定向至 `apple.com`）。
  2. 实际下发的是攻击者在免费终端管理平台 ITarian 注册（子域 `itstrq`）并生成的合法安装程序 `em_<token>_installer.msi`，安装包本身不含恶意组件以规避静态查杀。
  3. 受害者误将其当作修图软件安装后，终端立即按 `<token>` 从 `mdmsupport.comodo.com` 拉取攻击者租户的注册配置，主机随即被静默纳管并授予攻击者完整远程控制权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：远控下发计划任务关闭防护并植入 Lumma Stealer 窃密

* **行为序列与强迫交互**：
  1. 终端完成 ITarian 纳管后，平台自动下发两项 `Python_Procedure` 计划任务：其一修改 Microsoft Defender 排除项将整块 `C:` 盘移出扫描范围；其二以 `Magic Browser` User-Agent 下载并执行经 `PackLab Crypter` 加密的 Lumma Stealer 载荷。
  2. Lumma Stealer 与 C2 通信获取加密配置清单后，全面窃取受害主机的加密货币钱包文件、浏览器敏感数据及密码管理器数据库并回传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **前端统计与平台分流**：仿冒下载页 JavaScript 内置 `download_count` 统计逻辑，仅针对 Windows 终端投递恶意配置的 MSI 安装包，对 macOS 访客直接重定向至 `apple.com`。
* **无害化合法安装包与云端配置解析**：投递的 `em_<token>_installer.msi` 为 ITarian 正规签名安装器，本身不携带恶意文件或硬编码恶意配置；运行时依据文件名中的 `<token>` 向 `https://mdmsupport.comodo.com/enroll/resolve/token/<token>` 动态获取攻击者租户（`itstrq`）的纳管参数，绕过传统文件落地扫描。
* **远控后渗透与防护削弱**：借 ITarian 合法 `Python_Procedure` 计划任务机制，一端通过系统安全配置接口（`Add-MpPreference` 排除路径机制）屏蔽整个 `C:` 盘的 Microsoft Defender 检测，另一端拉取经 `PackLab Crypter` 保护的次级载荷。
* **Lumma Stealer C2 握手与配置解密**：初始 C2 交互向 `/api` 路径连续发送两条 `x-www-form-urlencoded` 格式 POST 请求（先报活 `act=life`，再以 `act=recive_message&ver=<version>&lid=<id>&j=` 拉取配置）；服务端返回 Base64 编码数据，解码后前 32 字节作为 XOR 密钥解密剩余字节，还原为声明窃密目标范围的 JSON 配置。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Social Media Malvertising Campaign Promotes Fake AI Editor Website for Credential Theft - Trend Micro](https://www.trendmicro.com/en_us/research/24/h/malvertising-campaign-fake-ai-editor-website-credential-theft.html)
