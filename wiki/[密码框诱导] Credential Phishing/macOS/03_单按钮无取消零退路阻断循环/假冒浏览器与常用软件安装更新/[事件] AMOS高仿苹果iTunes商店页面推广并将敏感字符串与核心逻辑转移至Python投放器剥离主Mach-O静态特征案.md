# [事件] AMOS高仿苹果iTunes商店页面推广并将敏感字符串与核心逻辑转移至Python投放器剥离主Mach-O静态特征案

* **攻击类型**：macOS 窃密木马分发与免杀对抗（恶意广告 / SEO 投毒 + 像素级品牌克隆（iTunes Store / Slack / Clean My Mac X）+ Python Dropper 跨语言逻辑剥离与符号混淆）
* **活跃时间与地区**：2023 年 4 月首次曝光（Cyble）→ 2023 年 5 月（\$1,000/月）→ 2024 年 2 月 15 日（X.com 恶意推广帖活跃）→ 2024 年 5 月（涨价至 \$3,000/月）→ 2024 年 9 月 6 日（Sophos X-Ops 发布本追踪报告） · 全球 · 定量指标：Sophos 报告前 6 个月全部 macOS 检出中**窃密木马（Infostealers）占比超过 50%**；AMOS MaaS 订阅价格在一年内涨至 **3 倍（\$1,000/月 → \$3,000/月）**；Telegram 招租广告宣称支持 **60+ 款加密货币钱包扩展插件**；报告披露的 X.com `Clean My Mac X` 恶意帖浏览量达 **230.5K Views**。
* **涉事软件与样本**：
  * **恶意家族**：Atomic macOS Stealer（AMOS，竞争家族包括 MetaStealer、KeySteal、CherryPie）；同源开放目录亦向 Windows 访客分发 **Rhadamanthys infostealer**
  * **Telegram 招租频道**：`ATOMIC MALWARE`（俄英双语广告，提供 Web 面板、`.dmg` 打包器、Telegram 日志回传及 `Google Restore` 防登出功能）
  * **仿冒品牌与钓鱼载体**：高仿苹果官方 **iTunes Store** 应用页面、高仿 **Slack** 下载站（`https://slackforbusiness.net/main.php`）、仿冒 **Clean My Mac X**（`macpaw.us`，由 X.com 认证账号 `patrick flannery / @patrick63414958` 推广）、仿冒 **Notion**、**Trello**、**Arc 浏览器**、**Todoist**；滥用的 **GitHub** 仓库（已下架）及多个公开目录（open directories）
  * **样本哈希与检测命名**：
    * SHA-256（来自 Figure 4 高仿 iTunes Store 页面关联样本）：`96f80fef3323e5bc0ce067cd7a93b9739174e29f786b09357125550a033b0288`
    * Sophos 检测签名：`OSX/InfoStl-*`、`OSX/PWS-*`
    * IoC 归档：`https://github.com/sophoslabs/IoCs/blob/master/Atomic-infostealer-IOCs.csv`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（MaaS 频道招租、SEO 投毒与 X.com 蓝标账号广告）

* **行为序列与强迫交互**：
  1. AMOS 开发者在公开 Telegram 频道（`ATOMIC MALWARE`）以 **\$3,000/月**（较 2023 年 5 月的 \$1,000/月翻三倍，另曾提供未公开定价的终身授权，声明不退款）出租完整窃密套装，包含 Web 管理面板、精美 `.dmg` 安装包、Telegram 实时回传以及所谓的 `Google Restore` 防登出模块。
  2. 购买服务的攻击者通过搜索引擎恶意广告（malvertising）与 SEO 投毒，将仿冒 Notion、Trello、Arc 浏览器、Slack、Todoist 等主流桌面工具的钓鱼站点推升至搜索结果顶部。
  3. 推广渠道进一步扩展至社交媒体：例如在 X.com 上，认证账号 `patrick flannery (@patrick63414958)` 于 2024 年 2 月 15 日发布推广帖（浏览量达 230.5K Views），诱导 Mac 用户点击 `macpaw.us` 免费下载 `Clean My Mac X`。
* **真实诱骗原话 / 界面文案**：

> **【X.com 恶意推广帖原话（`patrick flannery @patrick63414958`）】**
> * `"💻Clean My Mac X is an app to clean, maintain, and optimize your Mac. Free up space on MacBook, iMac, and even hard drives. Download it for free!"`（“Clean My Mac X 是一款用于清理、维护和优化 Mac 的应用。释放 MacBook、iMac 甚至硬盘空间。免费下载！”）
> * `"👉 Downoload free : macpaw.us"`（“点击免费下载：macpaw.us”，原文拼写为 `Downoload`）
>
> **【Telegram `ATOMIC MALWARE` 频道俄英双语招租原话（面向下游投放者）】**
> * `"ATOMIC MACOS STEALER (AMOS) (Первый и самый известный стиллер на MacOS)"`（“Atomic macOS Stealer (AMOS) —— macOS 上首个且最知名的窃密木马”）
> * `"Красивый dmg установщик"` / `"Отстук в телеграмм(лог + уведомление)"` / `"3000$/месяц Манибеков нет!"`（“精美的 dmg 安装包 / Telegram 实时回传（日志 + 通知）/ 3000 美元每月，不退款！”）
> * 另附 iOS 拓展预告帖（俄文译文）：`"Well, the iPhone is opened. We are expecting a new product for iOS to reach the masses. Tests showed success. The price will be appropriate."`（“iPhone 已被攻破。我们预计面向大众的 iOS 新产品即将推出。测试显示成功，价格也将相应制定。”）

![阶段 1 实景（报告原图）：ATOMIC MALWARE Telegram 频道发布的 AMOS 俄英双语招租广告（标价 3000$/месяц）](../../../../assets/report_screenshots/p1_perm/www-sophos-com-367895c1fd_644acb9b.png)

![阶段 1 实景（报告原图）：X 平台认证账号 @patrick63414958 发布的 Clean My Mac X 恶意广告帖（引流至 macpaw.us）](../../../../assets/report_screenshots/p1_perm/www-sophos-com-367895c1fd_973372df.png)

#### 阶段 2：诱导进入与下载（像素级高仿 iTunes Store / Slack 官方页与跨平台分流）

* **行为序列与强迫交互**：
  1. 点击引流链接的 Mac 用户会落入高度逼真的品牌克隆站点：包括像素级模仿**苹果官方 iTunes Store 应用详情页**的站点（实际分发 SHA-256 为 `96f80fef3323e5bc0ce067cd7a93b9739174e29f786b09357125550a033b0288` 的 AMOS 载荷）、冒充 Slack 官网的 `https://slackforbusiness.net/main.php`、冒充 MacPaw 的 `macpaw.us`，以及被滥用于托管安装包的 GitHub 仓库与网站开放目录（open directories）。
  2. 部分开放目录与双按钮钓鱼站同时面向双端投放恶意软件：例如 `slackforbusiness.net/main.php` 同时提供 Mac 与 Windows 下载按钮；在部分开源目录站点中，macOS 访客获取 AMOS `.dmg`，而 Windows 访客则被投递 `Rhadamanthys` 窃密木马。
* **真实诱骗原话 / 界面文案**：

> **【高仿 Slack 官方下载页文案（`https://slackforbusiness.net/main.php`）】**
> * `"Made for people. Built for productivity."`（“为人而造，专为高效打造。”）
> * `"DOWNLOAD FOR MAC"` / `"DOWNLOAD FOR WINDOWS"`（“下载 Mac 版” / “下载 Windows 版”）
> * `"Slack is free to try for as long as you'd like"`（“Slack 可按您的需要无限期免费试用”）

![阶段 2 实景（报告原图）：仿冒 Slack 官方下载页的钓鱼站点 slackforbusiness.net/main.php](../../../../assets/report_screenshots/p1_perm/www-sophos-com-367895c1fd_cfea81f8.png)

#### 阶段 3：端内强迫交互（诱导右键覆盖 Gatekeeper 校验与伪密码弹窗索密）

* **行为序列与强迫交互**：
  1. 截至报告发布时，所有在野 AMOS 样本均在官方 Mac App Store 之外分发，且未经过苹果加密签名与公证（notarized），直接双击运行会被 macOS Gatekeeper 阻止。
  2. 为突破系统拦截，攻击者通过社会工程引导受害者采用**右键点击并选择“打开”（right-click / Control-click and open）**的方式手动绕过 Gatekeeper。（Sophos 同时指出，2024 年秋季发布的 macOS 15 Sequoia 收紧了该机制，取消 Control-click 快捷覆盖，强制用户前往系统设置逐个批准未公证应用。）
  3. 样本启动后由前置 Python 投放器调度并拉起载荷，随即向用户弹出高仿系统提示框，索要 **macOS 登录密码**及非必要的敏感数据访问权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术 · 绕过未签名启动限制与索要系统密码】**
> * 安装引导步骤明确提示用户对下载软件执行“右键点击并打开（right-click and open）”以绕过系统拦截；随后恶意软件弹出对话窗，直接要求用户输入 macOS 系统密码（"a pop-up dialogue asking for the system password"）。

#### 阶段 4：全量窃密、反登出与带鉴权的 Web C2 面板收割

* **行为序列与强迫交互**：
  1. 恶意载荷遍历并导出受害机上的多类高价值资产：
     * **系统与凭证**：Apple Keychain 全部保存密码、Notes 备忘录、系统指纹信息（SystemInfo）及用户输入的 macOS 登录密码。
     * **9 款主流浏览器**：Safari（Cookies）、Chrome / Brave / Edge / Vivaldi / Yandex / Opera / OperaGX（Autofills、Passwords、Cookies、Wallets、Cards）、Firefox（Autofills、Cookies）。由于浏览器默认将加密后的自动填充数据与解密密钥存放在磁盘固定路径，恶意软件无需生物识别或主密码即可直接打包窃取。
     * **加密货币钱包与插件**：Electrum、Binance、Exodus、Atomic、Coinomi 桌面钱包及超过 60 款主流浏览器钱包扩展插件；并宣称通过 `Google Restore` 模块防止被盗 Google 账号触发登出校验。
  2. 窃取数据打包回传至带有用户名密码认证的 **AMOS 后台 Web C2 面板**，面板向运营者可视化展示感染统计与日志搜索界面，同时通过 Telegram 机器人实时推送新上线日志通知，随后由攻击者自用或在地下“logs”黑市批量售卖。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的额外界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **主 Mach-O 二进制符号与字符串全混淆**：Sophos X-Ops 在反汇编器中对比了早期版本与 2024 年新版 AMOS 的 Mach-O 二进制代码。早期版本中大量可读函数名（如 SpyCloud 曾逆向披露的 `filegrabber()`）与明文字符串直接暴露在主二进制内；而在新版 AMOS 中，函数符号与字符串已被全面混淆，显著提高传统静态签名与人工逆向门槛。
* **关键字符串与核心逻辑迁移至前置 Python 投放器（Python Dropper）**：为进一步规避杀毒软件针对 Mach-O 二进制的特征码扫描，近期 AMOS 变体（亦获 Bitdefender 报告印证）引入了前置 **Python Dropper**，将原本内嵌在 Mach-O 中的关键路径字符串与数据窃取函数剥离转移到 Python 脚本层：
  * Sophos 提取的 Python 样本片段显示，早期编译在 Mach-O 内的 **`filegrabber()`** 核心抓取函数已被**完全用 Python 重新实现**，并通过 Python 调用 **AppleScript** 完成文件遍历与收集，使得主 Mach-O 载荷体积与静态敏感字符串特征大幅剥离。
* **关联公开 IoC 与检测规则**：
  * 高仿 iTunes Store 页面分发样本 SHA-256：`96f80fef3323e5bc0ce067cd7a93b9739174e29f786b09357125550a033b0288`
  * 已知钓鱼域名：`slackforbusiness.net`（`https://slackforbusiness.net/main.php`）、`macpaw.us`
  * Sophos 检出家族名称：`OSX/InfoStl-*`、`OSX/PWS-*`
  * 公开 IoC 列表：`https://github.com/sophoslabs/IoCs/blob/master/Atomic-infostealer-IOCs.csv`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Atomic macOS Stealer Distribution via iTunes Store Clones & Function Migration to Python Droppers - Sophos X-Ops](https://www.sophos.com/en-us/blog/atomic-macos-stealer-leads-sensitive-data-theft-on-macos)
* [Atomic macOS Stealer Leads Sensitive Data Theft: Spoofing Notion, Trello, Arc & Slack and Migrating Filegrabber to Python Droppers - Sophos](https://www.sophos.com/ja-jp/blog/atomic-macos-stealer-leads-sensitive-data-theft-on-macos)
