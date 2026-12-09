# [事件] Sensor Tower旗下Luna等免费虚拟专网借屏蔽视频广告诱导安装根证书解密流量案

* **攻击类型**：高危权限诱导 · 隐蔽归属的免费 VPN/去广告应用诱导安装根证书（全机流量采集）
* **活跃时间与地区**：自 2015 年起持续运营，2020 年 3 月经 BuzzFeed News 调查曝光（Sophos 与 CNET 同期跟进报道） · 覆盖全球 iOS 与 Android 应用商店用户 · 涉事 20 余款应用累计下载量超过 3,500 万次；曝光前后苹果下架十余款违规应用（含 `Adblock Focus`，并对 `Luna VPN` 展开调查），谷歌下架 `Mobile Data` 并持续调查
* **涉事软件与样本**：幕后主体为移动应用分析公司 `Sensor Tower`（涉事应用未向用户披露其归属关系）；已溯源代表性应用包括 Google Play 端的 `Free and Unlimited VPN`、`Luna VPN`、`Mobile Data`、`Adblock Focus`，以及 Apple App Store 端的 `Adblock Focus` 与 `Luna VPN`；关键高危机制涉及通过外部网站引导安装根证书（Root Certificate）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：隐匿厂商归属与免费工具上架引流

* **行为序列与强迫交互**：
  1. 自 2015 年起，移动市场情报与数据分析公司 Sensor Tower 隐瞒真实开发商身份，在 Google Play 与 Apple App Store 累计运营至少 20 款免费 VPN 及广告拦截类移动应用（包括 `Luna VPN`、`Adblock Focus`、`Free and Unlimited VPN`、`Mobile Data` 等），合计吸引逾 3,500 万次下载。
  2. 相关应用在商店与使用过程中既未明示其与 Sensor Tower 的隶属关系，也未向用户清楚说明设备流量数据将被输送至 Sensor Tower 的商业分析产品（事后该公司负责人称隐匿归属系“出于竞争原因”）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段商店宣传页具体文案。

#### 阶段 2：规避商店限制与跳转外部网页诱导安装根证书

* **行为序列与强迫交互**：
  1. 鉴于根证书权限存在高安全风险，Google 与 Apple 均对应用内直接安装根证书施加严格限制。
  2. 为绕过两大应用商店的合规审查与权限约束，涉事 VPN 及去广告应用在用户完成安装后，并不在应用内直接申请相关能力，而是引导用户跳转至外部网站手动下载并安装其提供的根证书（Root Certificate）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 涉事 VPN 与广告拦截应用在安装完成后提示用户通过外部网站安装根证书，使证书签发方能够访问流经该手机的全部网络流量与数据。

#### 阶段 3：根证书信任落地与全机流量解密采集

* **行为序列与强迫交互**：
  1. 用户按外部页面指引在设备中安装并信任该根证书后，应用即可作为设备网络“第一跳”对经过手机的全部流量进行访问与监测。
  2. 采集到的用户应用使用与流量数据被持续回传并整合进 Sensor Tower 的商业分析平台，面向开发者、风投机构与发行商提供应用热度、使用趋势及营收洞察（尽管该公司宣称仅采集“匿名化”数据且安装时提供了免责声明，但安全研究指出所谓匿名化数据仍存在高度可再识别风险）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Analytics firm's VPN and ad-blocking apps are secretly grabbing user data](https://www.sophos.com/en-us/blog/analytics-firms-vpn-and-ad-blocking-apps-are-secretly-grabbing-user-data)
  * [Sensor Tower used VPN, ad-blocking apps to secretly grab user data, report says](https://www.cnet.com/tech/mobile/sensor-tower-used-vpn-ad-blocking-apps-to-secretly-grab-user-data-report-says)
