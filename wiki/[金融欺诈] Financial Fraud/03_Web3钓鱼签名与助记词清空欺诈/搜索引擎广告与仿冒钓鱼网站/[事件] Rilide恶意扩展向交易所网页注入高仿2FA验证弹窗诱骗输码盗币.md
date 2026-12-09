# [事件] Rilide恶意扩展向交易所网页注入高仿2FA验证弹窗诱骗输码盗币

* **攻击类型**：金融欺诈 · 恶意浏览器扩展（信息窃密与网页 DOM 注入）+ 恶意广告/PowerShell 投放 + 伪造 2FA 设备授权弹窗与邮件内容篡改盗币
* **活跃时间与地区**：2023 年 4 月首次由 Trustwave 披露（2023 年 8 月出现适配 Manifest V3 的新版本，2024 年 11 月末 VMRay 捕获新 PowerShell 投放样本，Pulsedive 于 2025 年 3 月完成全链条分析；相关域名 `tcl-black[.]com` 注册于 2024 年 10 月 5 日） · 全球范围（主要面向 Windows 桌面端 Chromium 内核浏览器用户及加密货币交易所、Webmail 账户用户） · 原文未披露具体受害人数与总涉案金额；2025 年 3 月 15 日 VirusTotal 检出显示其 PowerShell 投放脚本仅被 4 家安全厂商标记为恶意
* **涉事软件与样本**：
  * **伪装扩展**：Rilide 恶意浏览器扩展（伪装为 `Google Drive` 工具扩展并盗用 Google Drive 图标，声称可将网页内容保存至 Google Drive；另有研究观测到其伪装为 `Palo Alto` 扩展），目标浏览器覆盖 Google Chrome、Microsoft Edge、Brave Browser、Opera
  * **伴随投放木马/工具**：Aurora Stealer（Go 编写）、Ekipa RAT（VBA 宏）、恶意 PowerPoint / Publisher / Excel 文档、LNK 快捷方式修改器、PowerShell 多阶段加载器
  * **核心扩展文件与目录**：驻留路径 `%localappdata%\$MxNC2$JJ0wH`（或浏览器 User Data 目录）；核心文件含 `manifest.json`、`rules.json`、`config.js`、`ico.png`、`app.html`、`src\ToggleTest.js`（Service Worker）、`src\content\OpenRemove.js`、`src\content\AlertReceive.js`、`src\mails\Release.js`（原文亦提及 `src/content/Release.js`）
  * **关键样本哈希（2024 年 11 月 PowerShell 投放脚本 `.ps1`，2.15 KB）**：
    * SHA-256：`76afc4a7ef10d760c3fa42458e8f133f1ed4d76071ab6f4207037f64a4bffab7`
    * SHA-1：`286574e458cddb32032ba4935d7f8e2716cfcf2c`
    * MD5：`650052f23efde0ed4460b760134db8c6`
  * **Dead Drop Resolver 与 C2 基础设施**：
    * 比特币查询地址：`bc1qkljhfktumxjqa52yle0xzz9nd4jl40vzyyc066`（查询 `blockstream.info`、`bitcoinexplorer.org`、`api.blockcypher.com`、`mempool.space`、`api.bitcore.io`）
    * Base58 解码用比特币地址：`1Aybhtfb3TM36MDmULVXJVAFni8V8tR4aS`（解码为 C2 域名 `memento-mori[.]com` / `mmemento-mori[.]com`）
    * 二阶段载荷域名与 URL：`tcl-black[.]com`、`hxxps[://]tcl-black[.]com/1111[.]bs64`
    * 其余关联 IoC：`ashgrrwt[.]click`、`nch-software[.]info`（`hxxps[://]nch-software[.]info/1/2[.]exe`）、`nvidia-graphics[.]top`、`vceilinichego[.]ru`、`45[.]15[.]156[.]210`、`web-lox[.]com`、`assets[.]bnbcoinstatic[.]com`、`proyectopatentadomxapostol[.]com`、`blackfox[.]lol`、`pupkalazalupka[.]com`、`extension-login[.]com`、`tes123123t[.]com`、`extensionsupdate[.]com`、`hxxps[://]download[.]hdoki[.]org/yzxdhdxsqkmvcayrtevs/RiotRevelry1[.]0[.]2[.]exe`、`nightpredators[.]com`
  * **敏感权限与靶向平台**：读取系统 CPU/存储信息、访问浏览器本地存储（Local Storage）、读写剪贴板、截屏、通过 `declarative_net_request` 移除网页内容安全策略（CSP）响应头、向所有网页注入脚本；靶向加密货币交易所（Kraken、Bitget、Coinbase 等）、Webmail（Outlook、Yahoo、Gmail）及 Facebook、Google Pay 等站点

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：恶意广告、社媒与恶意文档投毒引流

* **行为序列与强迫交互**：
  1. **Trustwave 2023 年 4 月披露的早期双分支投放活动**：
     * **Campaign 1（恶意办公文档宏链条）**：攻击者通过未知投递渠道向目标发送包含恶意逻辑的 Microsoft Publisher 文件，进一步加载 Excel 工作簿并触发其中的 Ekipa RAT VBA 宏，由宏下载并执行 Rilide Loader（`.exe`）。
     * **Campaign 2（恶意 Google 广告链条）**：攻击者投放恶意 Google 广告（Google Ads），诱使用户点击并跳转至钓鱼网站，下载伪装或捆绑的 Go 语言编写的 Aurora Stealer 可执行文件，随后由其拉起 Rilide Loader（`.exe`）。
  2. **2023 年 8 月及后续 Manifest V3 适配版投放活动**：
     * 攻击者通过 PowerPoint 诱饵结合钓鱼网站获取 Rilide 窃密扩展；或利用 Twitter（现 X）诱饵吸引用户交互，重定向至钓鱼网站下载可执行文件并通过 `.lnk` 快捷方式配置加载恶意扩展；或采用与 Twitter 链条相同但起始入口改为 Google Ads 的方式投放；另有一支通过尚未明确分发路径的 PowerShell 加载器直接投递。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：Trustwave SpiderLabs 披露的 Rilide 早期双分支投放链条（Publisher/Excel/Ekipa RAT 宏与 Google Ads/钓鱼页/Aurora Stealer）](../../../assets/report_screenshots/p3_ff/www-helpnetsecurity-com-ccd63d181f_62d09c60.png)

#### 阶段 2：静默持久化安装高仿扩展与修改浏览器配置

* **行为序列与强迫交互**：
  1. 在早期 `.exe` / `.lnk` 链条中，Rilide Loader 修改浏览器快捷方式（Modified Browser Shortcut），强制浏览器在启动时加载 Rilide 窃密扩展。
  2. 在 2024 年 11 月 VMRay 捕获的 PowerShell 投放链条中，第一阶段 `.ps1` 脚本以 `-windowstyle hidden` 隐藏窗口启动第二层 PowerShell，经 Base64 解码、字符替换（`@` 替换为 `a`）及单字节/多字节异或（XOR 198 及密钥 `[37, 46, 201, 192, 220]`）解码出二阶段域名 `tcl-black[.]com` 并下载 `1111[.]bs64`。
  3. 第二阶段脚本执行字符替换（`%`→`d`、`$`→`a`、`!`→`b`、`@`→`B`）、Base64 解码、异或运算及 AES-256-CBC（PKCS7 填充）解密，通过 `iex` 执行第三阶段脚本。
  4. 第三阶段脚本获取当前用户 SID，生成 80 位随机字母数字字符串，将硬编码的 Base64 文件对写入 `%localappdata%\$MxNC2$JJ0wH` 目录。
  5. 脚本强行终止当前正在运行的 Google Chrome、Brave、Microsoft Edge 与 Opera 进程，定位各自用户数据目录（如 `%localappdata%/Google/Chrome/User Data`），篡改 `Secure Preferences`（Edge 为 `Preferences`）文件写入伪装为 `Google Drive` 工具的 Rilide 扩展配置，等待 4 秒后重新拉起浏览器完成静默驻留。
* **真实诱骗原话 / 界面文案**：

> **【扩展清单伪装文案（原文转述）】**
> * 扩展名称、描述及图标均伪装为 Google Drive 官方实用工具，宣称可帮助用户将内容保存至 Google Drive（"masquerades as a Google Drive utility that aims to help users save content to Drive"）。

![阶段 2 实景（报告原图）：Pulsedive 还原的三阶段 PowerShell 解密投放并写入 %localappdata%\$MxNC2$JJ0wH 及篡改 Chromium 浏览器加载 Rilide 的完整入侵链](../../../assets/report_screenshots/p3_ff/blog-pulsedive-com-8cd2de0e9c_03b6165d.png)

#### 阶段 3：停用安全策略、拦截网页会话与注入高仿 2FA 弹窗/篡改确认邮件

* **行为序列与强迫交互**：
  1. 浏览器重启加载 Rilide 扩展后，后台 Service Worker（`ToggleTest.js`）通过查询比特币 Dead Drop 地址 `bc1qkljhfktumxjqa52yle0xzz9nd4jl40vzyyc066` 获取关联地址 `1Aybhtfb3TM36MDmULVXJVAFni8V8tR4aS`，Base58 解码出 C2 服务器 `memento-mori[.]com`，上报系统信息并从 `/api/machine/injections`、`/api/machine/commands` 等接口拉取注入规则与指令（含可选反向代理配置）。
  2. 扩展利用 `rules.json` 定义的 `declarative_net_request` 规则修改网络请求响应头，直接移除目标网页的 Content Security Policy（CSP）限制，使恶意注入脚本得以绕过网页安全策略执行。
  3. 扩展向所有网页注入 `OpenRemove.js`、`AlertReceive.js` 与 `Release.js` 三个内容脚本，持续监听用户在加密货币交易所（Kraken、Bitget、Coinbase 等）、Webmail（Outlook、Yahoo、Gmail）及 Facebook、Google Pay 等页面上的操作并采集 Cookie、凭证、剪贴板数据及屏幕截图。
  4. 当受害者在已感染浏览器中访问加密货币交易所时，Rilide 的交易所专项脚本在后台自动发起加密货币提现（Automatic Withdrawal）请求；与此同时，扩展在前端网页动态注入一个高仿的“设备验证/设备授权”（Forged Device Authentication Dialog）弹窗，诱骗受害者输入真实 2FA 验证码以完成提现验证。
  5. 若受害者使用同一浏览器打开 Webmail（Outlook、Yahoo 或 Gmail）查看交易所发送的提现确认邮件，`Release.js` 会检测网页邮箱 DOM 并实时篡改邮件正文：将原本的“提现请求确认邮件”替换为“设备授权请求”（Device Authorization Request），诱骗受害者误以为只是授权新设备并交出授权码；Trellix 研究亦指出 Rilide 会篡改交易所发来的邮件内容以诱骗受害者在登录交易所时交出账户凭证。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Help Net Security / Trustwave SpiderLabs 研究人员披露）】**
> * 当后台发起自动提现请求时，扩展向受害者弹出伪造的设备认证对话框以骗取双因素认证（2FA）验证码（"While the withdrawal request is made in the background, the user is presented with forged device authentication dialog in order to obtain 2FA"）。
> * 若受害者在同一浏览器内打开邮箱，提现确认邮件会被实时替换为设备授权请求，诱骗受害者提供授权码（"The withdrawal request email is replaced with a device authorization request tricking the user into providing the authorization code"）。

#### 阶段 4：自动提现、剪贴板劫持与凭证资产收割

* **行为序列与强迫交互**：
  1. 受害者在伪造的设备授权弹窗或被篡改邮件的诱导下，将真实 2FA 验证码或邮件授权码输入页面。
  2. Rilide 后台交易所脚本直接截取该验证码并自动完成先前在后台提交的提现流程，将受害者交易所账户内的加密货币转出。
  3. 同时，扩展结合 `/api/machine/clipper` 指令通过 `AlertReceive.js` 读写剪贴板（支持地址替换劫持），并将采集到的账号凭证、浏览器历史记录、会话 Cookie、系统信息及截图持续回传至 C2 服务器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **一阶段 PowerShell 隐蔽解码与网络下载载荷（SHA-256: `76afc4a7ef10d760c3fa42458e8f133f1ed4d76071ab6f4207037f64a4bffab7`）**：
  * 投放脚本以 `"C:\Windows\system32\WindowsPowerShell\v1.0\powershell.exe" -windowstyle hidden -e ...` 无窗口启动，内部经字符替换（`@`→`a`）、两次 Base64 解码与两轮 XOR（先 `198` 后 5 字节循环密钥 `37, 46, 201, 192, 220`）还原二阶段 URL：
```powershell
$lUhpJ = ("kpC3/7WN/qCHo4b2sP@tgrfwv/+UrZ6oqfGIj4egrL7xlJeHt/GWt4OX+/s=")
$HgwsG = $lUhpJ.Replace("@", "a")
$TWJXW = [Convert]::FromBase64String($HgwsG) | ForEach-Object { $_ -bxor 198}
$ZLb8q = [System.Text.Encoding]::ASCII.GetString($TWJXW).Replace("@", "a")
$RUveK = [Convert]::FromBase64String($ZLb8q)
$QK9tt = [byte[]](37, 46, 201, 192, 220);
$eyMTA = 0;
$CJC2W = $RUveK | ForEach-Object {
$_ -bxor $QK9tt[$eyMTA++];
if ($eyMTA -ge $QK9tt.Length) {
$eyMTA = 0
}
}
$CJC2W
```
  * 下载 `hxxps[://]tcl-black[.]com/1111[.]bs64` 后，继续对响应字符串执行字符替换（`!`→`l`、`*`→`d`、`` `" ``→`T`、`'`→`H`、`;`→`F`）并 `iex` 执行；第二阶段再经字符替换（`%`→`d`、`$`→`a`、`!`→`b`、`@`→`B`）、Base64、XOR 与 AES-256-CBC（PKCS7）解密出安装脚本。
* **浏览器配置文件静默侧载与 Manifest V3 适配**：
  * 安装函数 `FCZoL` 与 `aRUC2M` 将硬编码 Base64 文件对写入 `%localappdata%\$MxNC2$JJ0wH`（对 `manifest.json` 额外做字符替换），终止 Chrome/Brave/Edge/Opera 进程后向其 `Secure Preferences` 或 `Preferences` 注入扩展条目并延时 4 秒重启浏览器。
  * 2023 年 8 月后的 Manifest V3 版本移除了远端代码执行依赖（不再使用外部托管脚本及 `executeScript()`、`eval()`、`new Function()`），改为将所有混淆 JS 模块内嵌于扩展包内，并借助 `declarative_net_request` 规则文件 `rules.json` 剥离目标网页 CSP 响应头。
* **核心扩展组件与 C2 Dead Drop 机制**：
  * 注入脚本分工：`OpenRemove.js`（监听交易所及 Facebook、Google Pay 等页面事件，按 Local Storage 配置窃取凭据与加密货币数据）、`AlertReceive.js`（剪贴板读写与劫持）、`Release.js`（识别 Outlook、Yahoo、Gmail DOM 并篡改/收集邮件内容）。
  * C2 动态解析与通信：通过 Blockstream、Bitcoin Explorer、Blockcypher、Mempool、Bitcore 五个区块链接口查询 BTC 地址 `bc1qkljhfktumxjqa52yle0xzz9nd4jl40vzyyc066`，将关联地址 `1Aybhtfb3TM36MDmULVXJVAFni8V8tR4aS` 经 Base58 解码为 C2 域名 `memento-mori[.]com`；随后通过 `/api/machine/init`、`/api/machine/injections`、`/api/machine/commands`、`/api/machine/settings`、`/api/machine/clipper`、`/api/machine/screenshot-rules`、`/api/machine/set-command` 接口交互。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Help Net Security (citing Trustwave SpiderLabs): Rilide browser extension steals MFA codes](https://www.helpnetsecurity.com/2023/04/07/extension-steals-mfa-codes)
  * [Pulsedive: Rilide - An Information Stealing Browser Extension](https://blog.pulsedive.com/rilide-an-information-stealing-browser-extension)
