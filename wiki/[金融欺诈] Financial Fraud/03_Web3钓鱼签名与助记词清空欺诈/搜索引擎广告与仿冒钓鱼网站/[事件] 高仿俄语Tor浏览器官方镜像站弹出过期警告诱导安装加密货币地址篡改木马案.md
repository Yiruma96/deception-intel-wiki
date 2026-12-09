# [事件] 高仿俄语Tor浏览器官方镜像站弹出过期警告诱导安装加密货币地址篡改木马案

* **攻击类型**：金融欺诈（高仿浏览器强制更新诱骗与 Webinject 加密货币/电子钱包地址篡改木马）
* **活跃时间与地区**：域名创建于 2014 年，2017 年–2019 年 10 月持续活跃 · 俄罗斯及俄语区（定向收割俄语暗网市场买家） · 4 个 Pastebin 推广账号累计浏览量超 500,000 次；已知 3 个比特币收款地址自 2017 年起累计收到 4.8 BTC（按 2019 年 10 月报告时价值超 40,000 美元），另存在 QIWI 电子钱包盗窃收益未计入
* **涉事软件与样本**：伪装俄语版官方 Tor Browser（实为基于 2018 年 1 月发布的 Tor Browser 7.5 篡改打包的 Windows 安装包）；钓鱼与下载域名 `torproect[.]org`（仿冒官方 `torproject.org`）、`tor-browser[.]org`；洋葱 C2 域名 `onion4fh3ko2ncex[.]onion`；Pastebin 推广账号 `antizapret`、`roscomnadzor`、`tor-browser-download`、`alex-navalnii`、`navalnii`、`obhod-blokirovki`；ESET 检测名 `JS/Agent.OBW`、`JS/Agent.OBX`；样本 SHA-1 `33E50586481D2CC9A5C7FB1AC6842E3282A99E08`；攻击者比特币地址 `3338V5E5DUetyfhTyCRPZLB5eASVdkEqQQ`、`3CEtinamJCciqSEgSLNoPpywWjviihYqrw`、`1FUPnTZNBmTJrSTvJFweJvUKxRVcaMG8oS`；受篡改组件 `extension-overrides.js`、`updater.exe`（重命名为 `updater.exe0`）、`HTTPS Everywhere` 扩展（`manifest.json` 与 `script.js`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：俄语论坛与 Pastebin 搜索引擎投毒引流

* **行为序列与强迫交互**：
  1. 攻击者早在 2014 年注册了 `tor-browser[.]org` 及与官方域名 `torproject.org` 仅差一个字母 `j` 的高仿域名 `torproect[.]org`（对俄语使用者而言，“torproect”近似西里尔字母转写，不易引发拼写怀疑）。
  2. 2017 年至 2018 年初，犯罪分子在多个俄语论坛大量发布垃圾推广信息，围绕暗网市场、加密货币、网络隐私及绕过俄罗斯联邦电信、信息技术和大众传媒监督局（Roskomnadzor）网络审查等热点话题，向潜在目标推销上述两个网站。
  3. 2018 年 3–4 月起，攻击者转而在 `pastebin.com` 注册多个账号并批量生成经过搜索引擎优化（SEO）的文本片段，在正文中堆砌毒品、加密货币、审查绕过及俄罗斯政治人物姓名等高频检索关键词；当受害者通过搜索引擎检索相关关键词进入 Paste 页面时，页首醒目的引流话术便会引导其点击伪造链接，甚至谎称该版本内置“防验证码（anti-captcha）”功能。4 个推广账号下的 Paste 页面累计浏览量超过 500,000 次。
* **真实诱骗原话 / 界面文案**：

> **【Pastebin 推广帖页首话术（报告英译版及中文直译）】**
> * `"BRO, download Tor Browser so the cops won't watch you. Regular browsers show what you are watching, even through proxies and VPN plug-ins. Tor encrypts all traffic and passes it through random servers from around the world. It is more reliable than VPN or proxy and bypasses all Roskomnadzor censorship. Here is official Tor Browser website: torproect[.]org / Tor Browser with anti-captcha: tor-browser[.]org / Save the link"`（“兄弟，下载 Tor 浏览器这样警察就不会监视你。普通浏览器即使使用代理和 VPN 插件也会暴露你在看什么。Tor 会加密所有流量并通过世界各地的随机服务器转发。它比 VPN 或代理更可靠，可绕过一切 Roskomnadzor 审查。这里是 Tor 浏览器官方网站：torproect[.]org / 带防验证码功能的 Tor 浏览器：tor-browser[.]org / 保存该链接”）

#### 阶段 2：假冒官网弹出强制过期警告并跳转下载木马安装包

* **行为序列与强迫交互**：
  1. 访客进入第一个站点 `torproect[.]org`（如 `/update/` 页面）时，无论本地实际使用的 Tor Browser 是否已是最新版本，页面均无差别展示一个红叉覆盖洋葱图标的俄语警告页，宣称访客的匿名性正面临威胁、浏览器已过时，并要求立即点击更新。
  2. 访客点击页面中央带有洋葱图标的「Обновить Tor Браузер」（更新 Tor 浏览器）按钮后，随即被重定向至第二个站点 `tor-browser[.]org`。
  3. `tor-browser[.]org` 伪装为“俄语官方 Tor Browser 下载页”，提供 Windows 7 / 8 / 10 安装程序下载（页面标注文件大小 `53,3 МБ`，未发现针对 Linux、macOS 或移动平台的木马化版本）。
* **真实诱骗原话 / 界面文案**：

> **【`torproect[.]org` 强制过期警告页文案（俄语截图原文 / 报告英译）】**
> * `"Ваша анонимность под угрозой!"` / `"Your anonymity is in danger!"`（“您的匿名性正处于危险之中！”）
> * `"ВНИМАНИЕ: Ваш TOR браузер устарел"` / `"WARNING: Your Tor Browser is outdated"`（“警告：您的 Tor 浏览器已过时”）
> * `"Нажмите на кнопку \"Обновить\" ниже"` / `"Click the button “Update”"`（“请点击下方的‘更新’按钮”）
> * 按钮文案：`"Обновить Tor Браузер"`（“更新 Tor 浏览器”）
>
> **【`tor-browser[.]org` 假冒下载页文案（俄语截图原文）】**
> * `"Скачать Тор браузер на русском"`（“下载俄语版 Tor 浏览器”）
> * `"На нашем официальном сайте вы можете скачать тор браузер на русском бесплатно."`（“在我们的官方网站上，您可以免费下载俄语版 Tor 浏览器。”）
> * 按钮文案：`"Скачать"`（“下载”）

![阶段 2 实景（报告原图）：torproect.org 弹出的俄语浏览器过期与匿名风险警告页](../../../assets/report_screenshots/p3_ff/www-welivesecurity-com-badc99f937_15266347.png)

![阶段 2 实景（报告原图）：tor-browser.org 高仿俄语 Tor 浏览器官方下载页面](../../../assets/report_screenshots/p3_ff/www-welivesecurity-com-badc99f937_d9ca57a4.png)

#### 阶段 3：安装防更新、去签名校验的木马化浏览器并触发洋葱 C2 回连

* **行为序列与强迫交互**：
  1. 受害者运行下载的 Windows 安装包后，获得一个基于正版 Tor Browser 7.5（2018 年 1 月发布）封装的完整可用浏览器，非技术人员日常使用几乎无法察觉异常。
  2. 在浏览网页过程中，恶意浏览器会自动屏蔽所有官方更新机制，同时禁用扩展数字签名校验，使被植入恶意代码的内置扩展 `HTTPS Everywhere` 在毫无报错的情况下随浏览器启动并常驻。
  3. 受害者每加载一个网页，恶意扩展注入的内容脚本 `script.js` 即自动在页面上下文中执行，通过 Tor 网络向洋葱 C2 服务器 `onion4fh3ko2ncex[.]onion` 发送当前访问的网址并下载远程 JavaScript 负载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：暗网市场充值页中间人劫持与收款地址静默篡改

* **行为序列与强迫交互**：
  1. 从 C2 下发的 JavaScript 负载以标准网页注入（`webinject`）方式在当前浏览页面上下文中执行，可实现表单抓取、页面内容抓取/隐藏/注入及伪造提示展示，定向针对俄罗斯最大的三个俄语暗网市场。
  2. 当受害者在目标暗网市场的个人账户页面准备通过比特币或俄罗斯本地支付服务 QIWI 直接充值时，木马脚本在页面渲染层自动将原本的官方/商户收款钱包地址静默替换为攻击者控制的比特币地址或 QIWI 钱包。
  3. 由于恶意脚本仅运行在 Tor Browser 内部网页上下文中，无法获取受害人真实物理 IP 与机器信息，却能使受害人在毫不知情的情况下将充值比特币直接汇入攻击者钱包。自 2017 年起，攻击者使用的 3 个比特币钱包已累计接收 4.8 BTC（逾 40,000 美元），且被篡改的 QIWI 钱包资金尚未计入该统计。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **基于正版二进制打包以规避查杀与感知**：样本底层完整复用官方 Tor Browser 7.5 的全部 Windows 二进制可执行文件，未对浏览器核心源码进行编译级修改，仅通过配置文件与随附扩展实施后门植入。
* **阻断升级与关闭扩展签名校验（`extension-overrides.js` & `updater.exe0`）**：
  * 攻击者修改浏览器默认配置 `extension-overrides.js`，全面关闭各类自动更新选项，并将官方更新程序 `updater.exe` 重命名为 `updater.exe0`，防止客户端日后自动更新至无毒官方版本而丢失持久化权限。
  * 将 `xpinstall.signatures.required` 配置项修改为禁用状态，使浏览器不再校验已安装扩展的数字签名，从而允许任意篡改内置扩展而不触发签名失效警告。
* **硬编码全局指纹（User-Agent）**：将浏览器默认 User-Agent 篡改为唯一硬编码字符串 `Mozilla/5.0 (Windows NT 6.1; rv:77777.0) Gecko/20100101 Firefox/52.0`，使服务端可根据该特征指纹直接识别木马化客户端流量。
* **篡改内置 `HTTPS Everywhere` 扩展注入全页脚本**：修改浏览器自带 `HTTPS Everywhere` 扩展的 `manifest.json` 文件，新增内容脚本 `script.js`，使其在用户访问任意网页加载时自动在当前页面上下文执行，回连洋葱域 C2 `onion4fh3ko2ncex[.]onion` 上报当前 URL 并拉取实施地址替换的 `webinject` JavaScript 负载（ESET 检出为 `JS/Agent.OBW`、`JS/Agent.OBX`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET WeLiveSecurity - Fleecing the onion via trojanized Tor Browser](https://www.welivesecurity.com/2019/10/18/fleecing-onion-trojanized-tor-browser)
