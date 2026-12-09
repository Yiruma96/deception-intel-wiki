# [事件] Roaming Mantis针对苹果生态构建连环弹窗落地页诱导系统设置批准恶意配置描述文件窃密案

* **攻击类型**：苹果配置描述文件（`.mobileconfig`）钓鱼诱导与路由器 DNS 劫持跨平台窃密（Apple Mobileconfig Phishing / DNS Hijacking）
* **活跃时间与地区**：2019 年 2 月下旬至 4 月（卡巴斯基 GReAT 于 2019 年 4 月披露；KSN 监测高峰为 2019 年 2 月 25 日至 3 月 20 日） · 俄罗斯、日本、印度、孟加拉国、哈萨克斯坦、阿塞拜疆、伊朗、越南等亚欧多国（实测窃得 Apple ID 后攻击者立即从中国香港发起登录尝试） · 定量指标：2019 年 2 月 25 日至 3 月 20 日同期安卓端联动载荷触发逾 6,800 次检测、波及逾 950 名独立用户；观测到数百台路由器遭 DNS 劫持篡改
* **涉事软件与样本**：苹果端核心载体为签名恶意 `.mobileconfig`（`PayloadType: Profile Service`，显示名 `Safety certificate`，组织 `sagawa-mqr.com`，标识符 `sagawa-mqr.com-service`，UUID `3C4DC7D2-E475-3375-489C-0BB8D737A653`）；签名开发者证书：`iPhone Developer: zeeyf79797@yahoo.co[.]jp (H9ZVAUUC37)`（UID `JB722KCVJ2`，TeamID/OU `9WNKS82QM8`，组织 `HgEKB Gb`）；设备信息回传接口 `https://ffakecg[.]com/apple/index.php/receive`；钓鱼与落地页域名：`ffakecg[.]com`、`sagawa-mwm[.]com`、`sagawa-mqd[.]com`、`sagawa-bz[.]com`、`nttdocomo-qae[.]com`、`nttdocomo-qat[.]com`；恶意 DNS：`171.244.33[.]114`、`171.244.33[.]116`；同期安卓联动家族：`sagawa.apk Type A`（`Trojan-Dropper.AndroidOS.Wroba.g` / `MoqHao` / `XLoader`，代表 MD5 `651b6888b3f419fc1aac535921535324`，通过 Twitter 账号如 `luckyone1232` 等动态获取 C2）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：路由器 DNS 劫持与仿冒物流/运营商落地页引流

* **行为序列与强迫交互**：
  1. Roaming Mantis 团伙持续利用内网路由器管理界面免认证、留存管理员会话或默认弱口令（如 `admin:admin`）等弱点，批量篡改数百台路由器的 DNS 配置，指向恶意解析地址 `171.244.33[.]114` 与 `171.244.33[.]116`。
  2. 同步配合仿冒日本快递企业佐川急便（`sagawa-*.com`）与电信运营商 NTT Docomo（`nttdocomo-*.com`）的钓鱼域名，将苹果 iOS 终端流量引流至新建的专用配置描述文件诱导落地页（同期 Android 访客则被分流投放更新版 `sagawa.apk Type A` 银行木马）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体引流文案。

#### 阶段 2：连环弹窗引导下载并前往系统设置安装恶意配置描述文件

* **行为序列与强迫交互**：
  1. 当 iPhone 用户访问该落地页时，页面依次弹出多条引导消息框，一步步指导用户允许下载携带第三方苹果开发者签名的恶意 `.mobileconfig` 配置描述文件。
  2. 描述文件将自身伪装为「安全证书」（`Safety certificate`），并宣称仅用于安装证书，诱导用户打开 iOS 系统设置面板手动点击安装并批准信任该描述文件。
* **真实诱骗原话 / 界面文案**：

> **【恶意 `.mobileconfig` 描述文件展示名称与诱导说明】**
> * 显示名称：`"Safety certificate"`（安全证书）
> * 描述文案：`"This document is only used to install certificates"`（该文档仅用于安装证书）
>
> **【原文转述话术（iOS 落地页连环引导）】**
> * 当 iPhone 用户访问该落地页时，页面连续弹出提示消息，逐步引导受害者下载并完成恶意 iOS 配置描述文件的安装操作。

![阶段 2 实景（报告原图）：恶意 iOS mobileconfig 配置描述文件 XML 内容及 Apple 开发者签名证书详情](../../../../assets/report_screenshots/p1_perm/securelist-com-f034a26373_92955509.png)

#### 阶段 3：描述文件静默上报设备硬件指纹并自动拉起 Apple ID 钓鱼页

* **行为序列与强迫交互**：
  1. 恶意 `Profile Service` 配置描述文件在系统设置中获批生效后，立即按预设清单采集设备核心标识信息——`DEVICE_PRODUCT`、`DEVICE_VERSION`、`UDID`、`ICCID`、`IMEI` 与 `MEID`，并自动回传至攻击者服务器 `https://ffakecg[.]com/apple/index.php/receive`。
  2. 设备信息回传完成后，流程自动在浏览器中打开高仿 Apple 官方登录钓鱼页面，诱导受害者输入 Apple ID 账号与密码。
* **真实诱骗原话 / 界面文案**：原文未披露高仿 Apple ID 页面逐字文案。

#### 阶段 4：实时异地撞库与双重认证（2FA）验证码收割

* **行为序列与强迫交互**：
  1. 卡巴斯基研究团队以测试账号实测发现，一旦受害者在钓鱼页提交 Apple ID 与密码，攻击者几乎实时即从中国香港发起真实账号登录尝试。
  2. 钓鱼页面随即无缝跳转至下一认证步骤，要求受害者输入苹果发送至其可信设备的双重认证（2FA）PIN 验证码，以绕过双因素防护完成账户接管。
  3. 报告同时警示，配置描述文件本身具备极高系统配置权限，同类手法还可进一步向目标设备注入恶意代理或 VPN 配置以实现全流量劫持监听。
* **真实诱骗原话 / 界面文案**：原文未披露双重认证页面逐字文案。

---

### 真实样本静态逆向与代码对抗特征

* **iOS Profile Service 配置描述文件机制**：攻击者使用经 Apple Worldwide Developer Relations CA 签发的第三方个人开发者证书（`zeeyf79797@yahoo.co[.]jp` / TeamID `9WNKS82QM8`）对 `Profile Service` 类型 `.mobileconfig` 签名，借「安全证书」话术诱导用户手工过审，从而在无需越狱的情况下合法触发系统级设备硬件标识采集并串联后续 Web 钓鱼。
* **同波次安卓端联动对抗升级（`sagawa.apk Type A`）**：同一活动周期内，安卓分支将加密载荷由 `\assets\a` 迁至 `\assets\bin` 并在解压前加入 4 字节偏移跳过（后续 4 月样本进一步引入 DES 算法）以对抗既有提取分析；C2 死信箱由 Outlook 邮箱切换至 Twitter 个人主页（如 `@luckyone1232` 等 6 个账号）存放中文编码地址；后门指令集新增 `getPhoneState` 至 20 项。
* **高层次缓解建议**：iOS 用户切勿下载和批准来源不明的第三方 `.mobileconfig` 配置描述文件；Android 用户禁用非官方商店安装 APK；家庭与办公网络应及时修改路由器默认管理口令、升级固件并定期核查 DNS 配置是否被篡改。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Roaming Mantis, part IV: Apple mobileconfig phishing](https://securelist.com/roaming-mantis-part-iv/90332)
