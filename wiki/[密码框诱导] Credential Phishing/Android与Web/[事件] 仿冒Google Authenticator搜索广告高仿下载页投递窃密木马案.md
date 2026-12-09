# [事件] 仿冒Google Authenticator搜索广告高仿下载页投递窃密木马案

* **攻击类型**：品牌仿冒恶意广告与恶意软件投递（Google 搜索赞助广告品牌欺骗 × 中间域多跳重定向 × 仿冒 Google Safety Center 下载页 × GitHub 托管签名窃密木马 DeerStealer）
* **活跃时间与地区**：2024 年 7 月（Malwarebytes 于 2024 年 7 月披露，此前沙箱平台 AnyRun 曾捕获同类分发站点与载荷） · 全球范围（桌面端 Windows 用户；广告主信息显示地区为美国 `United States`，恶意页面源码中含俄语注释） · 原始报告披露 5 个关联恶意域名、2 个 DeerStealer 载荷 SHA-256 哈希及 2 个 C2 域名。
* **涉事软件与样本**：
  * **被仿冒正版应用与品牌**：Google Authenticator（Google Safety Center 页面样式）
  * **伪装广告主与代码托管账号**：Google 搜索广告主身份 `Larry Marr`（显示 `Advertiser identity verified by Google`、`Location: United States`）；GitHub 账号 `authe-gogle` 下的 `authgg` 仓库
  * **伪装安装包与数字签名**：`Authenticator.exe`（11.6 MB，报告发布前一天由 `"Songyuan Meiying Electronic Products Co., Ltd."` 数字签名，分析时签名仍处于有效状态）
  * **恶意家族**：`DeerStealer`（Malwarebytes 检出名 `Spyware.DeerStealer`）
  * **恶意/仿冒域名**：`chromeweb-authenticators[.]com`（与广告观测同日通过 `NICENIC INTERNATIONAL GROUP CO., LIMITED` 注册）、`chromeweb-authenticatr[.]com`、`vcczen[.]eu`、`tmdr7[.]mom`、`kejip[.]com`
  * **C2 外传域名**：`vaniloin[.]fun`、`mundoparachicas[.]space`
  * **载荷 SHA-256 哈希**：
    * `5d1e3b113e15fc5fd4a08f41e553b8fd0eaace74b6dc034e0f6237c5e10aa737`
    * `b83fad3d2b0e83e565d23c914b06ac2934258616d55d211fe78032c918f814dc`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：滥用“已验证”Google 搜索赞助广告实施品牌仿冒引流

* **行为序列与强迫交互**：
  1. 受害者在 Google 搜索 `Google Authenticator` 时，搜索结果顶部出现一条标注为 `Sponsored` 的恶意赞助广告，其显示域名直接仿冒为 `google.com` / `https://www.google.com`，标题与描述宣称为“Official Website”。
  2. 点击广告右上角“About this advertiser”面板可见 `Advertiser identity verified by Google`（已通过 Google 身份验证），但实际登记广告主为个人名称 `Larry Marr`（所在地 `United States`），与 Google 官方毫无关联。
  3. 受害者点击该伪造广告后，浏览器流量经由攻击者控制的多个中间域名实施连续重定向，最终落地至仿冒下载站点。
* **真实诱骗原话 / 界面文案**：

> **【Google 搜索赞助广告标题与文案（截图实拍）】**
> * `Sponsored` / `google.com` / `https://www.google.com`
> * "Google Authenticator"
> * "Official Website — Authenticator generates two-factor authentication (2FA) codes in your browser. Authenticator generates two-factor authentication codes in your browser."（“官方网站 — Authenticator 可在浏览器中生成双因素认证（2FA）验证码。Authenticator 可在浏览器中生成双因素认证验证码。”）
> * 广告主核验栏："Advertiser identity verified by Google" / "Advertiser: Larry Marr" / "Location: United States"（“广告主身份已由 Google 验证” / “广告主：Larry Marr” / “地区：美国”）

![阶段 1 实景（报告原图）：仿冒 Google Authenticator 的赞助广告伪装显示 google.com 官方网址并通过 Larry Marr 虚假认证信息误导点击](../../assets/report_screenshots/p2_cred/www-malwarebytes-com-1688531704_52573443.png)

---

#### 阶段 2：高仿 Google Safety Center 下载页与 GitHub 签名载荷投递

* **行为序列与强迫交互**：
  1. 经中间域名跳转后，受害者进入高仿 Google 安全中心样式的钓鱼网站 `chromeweb-authenticators[.]com`（与广告观测同一天在 `NICENIC INTERNATIONAL GROUP CO., LIMITED` 注册），页面顶部伪造 `Google Safety Center` 标志，中央展示盾牌图标与醒目下载按钮。
  2. 受害者点击页面上的 `Download Authenticator` 按钮后，页面前端代码触发从攻击者创建的 GitHub 账号 `authe-gogle` 仓库 `authgg` 拉取名为 `Authenticator.exe`（大小 11.6 MB）的可执行文件。
  3. 借由 GitHub 这一受信任云端代码托管平台，载荷得以绕过常规企业网络或浏览器对未知下载站点的拦截。
* **真实诱骗原话 / 界面文案**：

> **【高仿 Google Safety Center 下载页文案（截图实拍）】**
> * 页面导航栏："Google Safety Center"
> * 主标题："Google Authenticator works every day to make the internet safer for everyone"（“Google Authenticator 每天都在努力让互联网对每个人都更安全”）
> * 下载按钮："Download Authenticator"（“下载 Authenticator”）

![阶段 2 实景（报告原图）：chromeweb-authenticators.com 高仿 Google Safety Center 页面诱导点击下载并从 GitHub 投递 11.6 MB 的 Authenticator.exe](../../assets/report_screenshots/p2_cred/www-malwarebytes-com-1688531704_b1ebb0cd.png)

---

#### 阶段 3：诱导本地运行伪装桌面端验证器并绕过系统签名校验

* **行为序列与强迫交互**：
  1. 浏览器下载记录显示已完成 `Authenticator.exe`（11.6 MB）下载，受害者在试图提升自身账号 2FA 安全性的心理驱使下，双击运行该伪装桌面版验证器安装包。
  2. 该恶意可执行文件在投放前一天刚使用 `"Songyuan Meiying Electronic Products Co., Ltd."` 的有效代码签名证书完成数字签名，借此降低操作系统与安全软件对未签名程序的高危拦截概率。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体弹窗话术。

---

#### 阶段 4：DeerStealer 窃密木马执行与个人敏感数据外传

* **行为序列与强迫交互**：
  1. `Authenticator.exe` 落地运行后释放并执行 `DeerStealer`（`Spyware.DeerStealer`）窃密木马载荷。
  2. 木马收集受害者终端上的个人敏感数据与凭据信息，并回传至攻击者控制的 C2 服务器 `vaniloin[.]fun`（及关联 C2 `mundoparachicas[.]space`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **页面源码与托管渠道对抗**：
  * Malwarebytes 对 `chromeweb-authenticators[.]com` 页面源码进行静态审查时发现，负责从 GitHub 仓库（`authe-gogle/authgg`）拉取 `Authenticator.exe` 的脚本中包含**俄语编写的开发者注释**。
  * 利用 GitHub 公共 Release/仓库作为实际载荷分发源，使下载流量的终端源站指向高信誉云基础设施，规避基于静态黑名单域名的边界阻断。
* **代码签名滥用与多域轮换**：
  * 样本 `Authenticator.exe` 使用了在报告分析前一天签发的有效代码签名证书（签发主体：`"Songyuan Meiying Electronic Products Co., Ltd."`）。
  * 基础设施方面同时配置了多个仿冒变体与跳转/C2 域名（`vcczen[.]eu`、`tmdr7[.]mom`、`chromeweb-authenticators[.]com`、`chromeweb-authenticatr[.]com`、`kejip[.]com`），均与 NiceNIC 注册通道及 DeerStealer 载荷（SHA-256：`5d1e3b113e15fc5fd4a08f41e553b8fd0eaace74b6dc034e0f6237c5e10aa737`、`b83fad3d2b0e83e565d23c914b06ac2934258616d55d211fe78032c918f814dc`）关联。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Malwarebytes: Threat actor impersonates Google via fake ad for Authenticator](https://www.malwarebytes.com/blog/threat-intel/2024/07/threat-actor-impersonates-google-via-fake-ad-for-authenticator)
