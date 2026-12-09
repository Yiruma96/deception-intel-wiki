# [事件] 假加密交易平台借appleabc1第三方分发站诱导安装mobileconfig采集UDID注册超级签名并双端投递恶意包案

* **攻击类型**：社会工程学诱骗（交友投资诈骗）、应用分发管控绕过（iOS 超级签名 / 描述文件滥用）、跨平台仿冒金融应用分发
* **活跃时间与地区**：2021 年 5 月披露（Sophos “CryptoRom” 行动首篇报告） · 全球（重点波及亚太及欧美加密投资受害者；服务器开放目录中发现来自日本、马来西亚、韩国及中国公民的护照与身份证件影像） · 单一涉案服务器托管数百款仿冒金融与加密交易应用
* **涉事软件与样本**：仿冒香港金道集团（Goldenway Group）、Barclays、Gemini、Bitwala、Kraken、Binance、BitcoinHK、Bittrex、BitFlyer、TDBank 等知名平台；涉诈与第三方分发域名含 `app.jindaojy.buzz`、`appleabc1[.]com`、`abcv120[.]com`、`sj9956[.]com`；配置描述文件标识 `com.eletradeapp.jdjy`（显示名「金道交易 --【点击安装】」）；Sophos 检测家族 `Andr/FakeApp-DC`、`iPh/FakeApp-DD`、`iPh/FakeApp-DE`；资金通道为香港地区个人银行电汇账户及攻击者加密货币钱包（完整 IoC 清单由 Sophos GitHub 归档）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：交友平台接触与即时通讯引流

* **行为序列与强迫交互**：
  1. 攻击者使用盗取或精心包装的社交头像在交友与社交媒体平台建立联系，取得信任后将对话转移至即时通讯软件（如 WhatsApp），并以新冠疫情为由回避线下见面。
  2. 顺势推介加密货币或证券投资机会，直接向受害者发送仿冒知名交易机构（如香港金道集团 Goldenway）的专属下载链接，催促点击下载并注册。
* **真实诱骗原话 / 界面文案**：

> **【即时通讯引流聊天原话（报告实景截图）】**
> * 「你在点击下载注册一下」（附仿冒链接 `http://app.jindaojy.buzz`）
>
> **【原文转述话术】**
> * 以新冠疫情为由推脱线下见面，在建立信任后持续鼓动受害者下载加密货币交易应用并购买加密资产转入钱包。

![阶段 1 实景（报告原图）：Sophos 披露的即时通讯引流聊天截图，攻击者发送仿冒金道下载链接 app.jindaojy.buzz 并催促点击下载注册](../../../../assets/report_screenshots/p1_perm/www-sophos-com-7524dac8f1_728cf78b.png)

#### 阶段 2：双端分流仿冒页与伪造商店诱导

* **行为序列与强迫交互**：
  1. 受害者打开与被仿冒品牌高度贴合的双端分流落地页（如 `app.jindaojy.buzz/index_en.htm`），页面按设备系统提供多路 iOS 与 Android 下载入口。
  2. iOS 访问者点击下载后被重定向至高仿 App Store 布局并配有虚假好评的第三方分发页，触发配置描述文件下载；Android 访问者则直接被引导侧载封装远程交易页的恶意 APK。
* **真实诱骗原话 / 界面文案**：

> **【仿冒双端下载落地页界面文案（报告实景截图）】**
> * 展示仿冒 `GW` 图标、版本号 `"1.0.5(BUILD 4) - 12.35 MB"`，并提供 `"IOS Download1"` / `"IOS Download2"` / `"IOS Download3"` 与 `"Android1"` / `"Android2"` 多路下载按钮及「中文 / English」切换。

![阶段 2 实景（报告原图）：仿冒金道交易平台的双端分流下载页，呈现高仿品牌图标与多路 iOS/Android 下载按钮](../../../../assets/report_screenshots/p1_perm/www-sophos-com-7524dac8f1_9c6a2fa6.png)

#### 阶段 3：描述文件授权、UDID 上报与超级签名侧载

* **行为序列与强迫交互**：
  1. 攻击者依托 `appleabc1[.]com`、`abcv120[.]com` 等第三方商业分发站滥用苹果 Ad-Hoc 测试分发（“超级签名”）流程，诱导 iOS 用户允许下载并在系统设置中批准安装 `.mobileconfig` 配置描述文件。
  2. 描述文件生效后自动采集本机 UDID 等硬件属性并上报至服务端，将受害者设备实时注册进攻击者控制的苹果开发者账号测试名额，随即推送重签名 IPA 包绕过 App Store 审查；部分变体则改用 MDM Web Clip 将伪装网页应用直接固定至主屏幕。
* **真实诱骗原话 / 界面文案**：

> **【配置描述文件安装提示文案】**
> * 组织名：「授权安装进入下一步」（`"Authorize installation to the next step"`）
> * 显示名：「金道交易 --【点击安装】」（`"Golden Way Trading --【Click to install】"`）
> * 描述信息：「该配置文件帮助用户进行APP授权安装！」（`"This configuration file helps users with APP license installation!"`）

#### 阶段 4：端内虚假交易、证件收集与封号收割

* **行为序列与强迫交互**：
  1. 安装并启动仿冒客户端后，应用要求注册账户（部分样本强制填写邀请码以筛选定向目标），呈现含实时行情、资产钱包、充提功能及内置人工客服的高仿交易界面（多款不同品牌假 App 背后由同一组客服统一应答）。
  2. 诱导受害者通过电汇向香港地区动态更换的个人银行账户入金，或直接向攻击者钱包转入加密货币，并要求上传护照、身份证、驾照及转账水单作为“充值核验凭证”；待受害者申请提现时，对方先以借口拖延，随后彻底封锁账户卷走全部资产。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 引导受害者注册账号并向指定的香港个人银行账户电汇或转入加密资产；在受害者提出提现请求时，先以各类借口阻挠推诿，最终直接封停账号。

---

### 真实样本静态逆向与代码对抗特征

* **iOS Profile Service 超级签名架构**：恶意 `.mobileconfig` 声明 `Profile Service` 类型并请求采集设备 `UDID`、`IMEI`、`ICCID`、系统版本及机型等属性，借由回调接口自动完成开发者设备绑定与专属重签名 IPA 推送，从而规避 App Store 审核与企业证书集中吊销。
* **MDM Web Clip 轻量伪装**：部分 iOS 分发路径改以 MDM Web Clip 配置直接向主屏幕写入指向虚假 Web 交易端的快捷图标，以原生客户端外观规避安装包签名校验。
* **Android WebView 套壳与字符串混淆**：Android 端样本将涉诈交易页 URL 硬编码于包内并通过 `WebView` 渲染仿冒界面；关键服务端 URL 及敏感常量采用开源混淆框架 `StringFog`（结合 Base64 与硬编码密钥异或）进行编码，以对抗常规静态特征提取。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Fake Android and iOS Trading & Cryptocurrency Apps Distributed via .mobileconfig UDID Registration - Sophos](https://www.sophos.com/en-us/blog/fake-android-and-ios-apps-disguise-as-trading-and-cryptocurrency-apps)
