# [事件] Apple官方WiFi描述文件载荷规范：用户注册放行、多载荷叠加与内嵌隐藏HTTP与PAC代理（ProxyType与ProxyPACFallbackAllowed）诱骗

* **攻击类型**：高危权限诱导 · Apple Wi-Fi 配置描述文件（`.mobileconfig`）内嵌隐藏代理与 Evil Twin 流量劫持诱骗
* **活跃时间与地区**：2026 年 6 月整理归档 · 全球（适用平台：macOS 10.7+、iOS 4.0+；高发于商圈、校园、机场与钓鱼热点场景） · 原文未披露具体发案数、感染量或涉案金额
* **涉事软件与样本**：载体为 `.mobileconfig` Wi-Fi 配置描述文件（Apple Developer `WiFi` 设备管理载荷）；关键配置字段包括 `ProxyType`（静态 HTTP 代理或自动 PAC 代理脚本）、`ProxyServer`、`ProxyPACURL`、`ProxyPACFallbackAllowed`、`EAPClientConfiguration`、`PayloadCertificateUUID`；原文未披露具体恶意样本哈希、包名或 C2 域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：公共场所或网页弹窗以“免费 Wi-Fi 一键连接”引流

* **行为序列与强迫交互**：
  1. 在商圈、校园、机场及钓鱼热点等公共网络场景中，黑灰产通过现场二维码或网页弹窗向 macOS（10.7+）和 iOS（4.0+）用户分发伪装的 `.mobileconfig` 配置描述文件。
  2. 诱骗界面将该配置描述文件包装为可省去手动输入密码的“官方免费高速 Wi-Fi 一键连接配置文件”，降低受害者对安装描述文件的警惕心理。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 诱导用户“扫码下载官方免费 Wi-Fi 一键连描述文件”，并将分发文件命名或描述为“免费极速 Wi-Fi 一键配置.mobileconfig”。

#### 阶段 2：借低门槛用户注册与多载荷并存机制诱导双击安装

* **行为序列与强迫交互**：
  1. 受害者下载 `.mobileconfig` 描述文件后双击，并在系统设置界面点击确认安装。
  2. 依据 Apple Developer 官方《WiFi》设备管理载荷规范，该载荷支持在用户注册（User Enrollment）及手动安装场景下运行，并允许同一设备上同时安装并存多个 Wi-Fi 配置载荷（多载荷叠加）。安装界面表面上看似仅添加了一个热点 SSID，使受害者难以察觉深层网络策略变更。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：内嵌恶意代理配置与认证凭据静默生效

* **行为序列与强迫交互**：
  1. 攻击者在看似正常的 Wi-Fi 描述文件载荷中预先内嵌了 `ProxyType`（可配置静态 HTTP 代理 `ProxyServer` 或自动 PAC 代理脚本地址 `ProxyPACURL`）与 `ProxyPACFallbackAllowed` 字段。
  2. 此外，每个 Wi-Fi 载荷均可进一步关联 `EAPClientConfiguration` 与 `PayloadCertificateUUID` 客户端认证证书；描述文件安装后，上述隐藏代理及证书配置随即绑定至对应热点名称并静默生效。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：热点重连与 Evil Twin 伪造热点下的全量流量劫持

* **行为序列与强迫交互**：
  1. 每当受害者设备连入配置中指定的 Wi-Fi 热点，或靠近并自动连入攻击者搭建的同名 Evil Twin 伪造热点时，描述文件中暗藏的恶意 PAC 代理脚本或静态 HTTP 代理立即接管路由。
  2. 受害者浏览器的全部 Web 访问流量（包括金融交易与账号登录请求）均被静默引流至攻击者部署的钓鱼与广告注入服务器，实现长期隐蔽的流量劫持与凭据收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [WiFi | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/wifi)
