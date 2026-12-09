# [事件] Roaming Mantis包裹短信按系统分流诱装假Chrome更新与iCloud钓鱼

* **攻击类型**：短信钓鱼（Smishing）· 地理围栏过滤与终端操作系统分流（Android 假浏览器更新侧载 RAT / iOS 本地化 Apple ID 凭证钓鱼）
* **活跃时间与地区**：2022 年初起持续观测，本案集中爆发于 2022 年 7 月（7 月 4 日截获样本，7 月 18 日公开披露） · 本轮行动主要针对**法国**（历史同源活动亦涉及日本、韩国、中国台湾、德国、英国与美国） · Sekoia 观测到超过 **90,000 个独立 IP** 请求 MoqHao C2 服务器，估算造成法国约 **70,000 台 Android 设备**失陷；单个载荷 IP（`134[.]119[.]205[.]21`）关联解析超 5,000 个动态子域名，并识别出 9 台活跃 C2 服务器
* **涉事软件与样本**：威胁团伙为 **Roaming Mantis**（经济利益驱动型入侵集合）；Android 恶意家族为 **MoqHao**（又称 Wroba、XLoader for Android），伪装为 Chrome 浏览器更新安装包（SHA-256: `83ba2b1c0352ea9988edeb608abf2c037b1f30482bbc05c3ae79265bab7a44c9`）；短信短链域名通过 GoDaddy 注册或滥用 `duckdns.org`，代表性域名包括 `coqrf.xpddg[.]com`、`znjjq.udsuc[.]com`、`gesee.udsuc[.]com`、`bswhd.mrheu[.]com`；死信箱服务滥用 Imgur 用户主页（`shaoye11` 至 `shaoye99`）；代表性 C2 托管于 EHOSTIDC 与 VELIANET 自治系统（如解密示例 `107.148.243[.]103:28867`）；高危权限涵盖短信收发/拦截、悬浮窗覆盖（`SYSTEM_ALERT_WINDOW`）、通讯录与存储读取及开机自启

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（包裹派送异常短信群发）

* **行为序列与强迫交互**：
  1. 2022 年 7 月起，Roaming Mantis 向法国移动电话用户大范围群发伪装成快递包裹派送通知的钓鱼短信（Smishing），2022 年 7 月 4 日分析人员在两部测试手机上截获 4 条同类恶意短信。
  2. 短信内嵌经过动态域名或 GoDaddy 注册域名构造的恶意短链，诱使收件人点击链接核查包裹投递状态。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼短信原话（源自 Sekoia 报告对法语短信截图的英文转译）】**
> * `"Your package has been sent. Please check it and receive it."`（“您的包裹已发出，请查看并查收。”）

#### 阶段 2：地理围栏校验与终端 OS 双路分流

* **行为序列与强迫交互**：
  1. 受害者点击短信链接后，服务端实时校验来访请求的网络归属地（IP）与设备标识（`User-Agent`）。
  2. **地理围栏屏蔽**：若访客 IP 不在目标国家（法国）境内，服务端直接返回 `404 Not found`，以此规避跨区域安全扫描与沙箱探测。
  3. **Android 分流路径**：若识别为法国境内的 Android 设备，服务端下发内含 JavaScript 脚本的 HTML 页面，弹出提示框诱导用户下载安装伪装为“浏览器更新”的恶意 APK。
  4. **iOS 分流路径**：若识别为法国境内的 iPhone 设备，服务端将页面重定向至本地化法语版本的仿冒 Apple ID 登录钓鱼页面。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 面向 Android 访问者的恶意网页通过 JavaScript 弹窗发出警示，诱骗用户将恶意 APK 作为“Web 浏览器更新”（web browser update）下载至本地；面向 iOS 访问者的落地页则以法语界面完整仿冒官方 Apple ID 登录入口。

#### 阶段 3：端内权限诱导与高仿表单输入

* **行为序列与强迫交互**：
  1. **Android 端侧载授权**：受害者下载并执行恶意 APK 后，应用图标与名称全程伪装为 Chrome 浏览器；随后借此伪装身份主动向系统及用户申请读取、接收与发送短信等高危权限，并声明悬浮窗与开机自启权限。
  2. **iOS 端凭据输入**：iPhone 受害者在与当地语言匹配的法语高仿 Apple 登录框中输入 Apple ID 账号与密码等敏感信息（钓鱼页面同时加载 `Card.js` 等子资源文件用于信息采集）。
* **真实诱骗原话 / 界面文案**：原文未披露权限弹窗或钓鱼表单内部的逐字提示文案。

#### 阶段 4：死信箱寻址与全量资产窃密

* **行为序列与强迫交互**：
  1. Android 端 MoqHao 木马运行后，连接硬编码在样本中的合法图片托管网站 Imgur 个人资料页（如 `hxxps://imgur[.]com/user/shaoye99/about`），从简介文本特定分隔符间提取经 DES 加密的 C2 服务器 IP 与端口。
  2. 结合 iOS 端钓鱼页面收割的 Apple 凭据，攻击者可全面获取受害者的本地系统数据、SD 卡文件、应用数据、短信、通话记录、通讯录以及 iCloud 备份与 iMessage 内容。
  3. 窃取到的敏感数据被进一步用于实施敲诈勒索、转卖至其他犯罪团伙或支撑后续高价值目标入侵行动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **端侧权限与基础设施特征**：
  * **死信箱隐蔽寻址（Dead Drop Resolver）**：MoqHao 未将真实 C2 直接硬编码于客户端，而是利用 `shaoye11` 至 `shaoye99` 等 Imgur 账号简介栏位存放特定标记包裹的 DES 加密字符串，解析后动态获取最终 C2 端点，提升基础设施抗打击与轮换灵活性。
  * **核心高危权限清单**：样本在配置中集中声明短信拦截与操作（`RECEIVE_SMS`、`READ_SMS`、`SEND_SMS`、`WRITE_SMS`、`BROADCAST_SMS`）、界面覆盖（`SYSTEM_ALERT_WINDOW`）、隐私读取（`READ_CONTACTS`、`READ_PHONE_STATE`、`GET_ACCOUNTS`）以及持久化保活（`RECEIVE_BOOT_COMPLETED`、`WAKE_LOCK`）等权限。
  * **基础设施指纹与检测锚点**：Android 载荷投放服务器（开放 `443`、`5985`、`10081`、`47001` 端口）共用同一 TLS 证书（SHA-256: `76de629b3e446e99d45541e95da0bfa18db43a48daa23f5551fdbde0c295a36c`）；Apple 钓鱼页（开放 `80`、`5432`、`5985`、`47001` 端口）可通过子资源 `Card.js` 哈希（`6d5516bbbebba2d51878f1e791b642f3b2944270b8e84770f15a16376b202213`）进行关联追踪。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Sekoia: Ongoing Roaming Mantis Smishing Campaign](https://blog.sekoia.io/ongoing-roaming-mantis-smishing-campaign-targeting-france)
