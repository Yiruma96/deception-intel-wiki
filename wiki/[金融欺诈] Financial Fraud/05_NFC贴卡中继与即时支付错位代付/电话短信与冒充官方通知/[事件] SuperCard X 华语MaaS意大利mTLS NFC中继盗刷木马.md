# [事件] SuperCard X 华语MaaS意大利mTLS NFC中继盗刷木马

* **攻击类型**：高危权限诱导 · 电话导向攻击投递（TOAD）+ 侧载恶意 APK + NFC 实时中继盗刷
* **活跃时间与地区**：2025 年 4 月 18 日披露活跃 · 主要针对意大利（华语背景 MaaS 模式支持多地分支本地化运营；同期美国亦出现华语背景 NFC 盗刷逮捕案） · 原文未披露具体受害人数与涉案金额，披露时样本在主流杀软中检出率极低（FUD）
* **涉事软件与样本**：恶意家族 `SuperCard X`（源自德国达姆施塔特工业大学开源项目 `NFCGate`，与 2024 年捷克 `NGate` 高度同源），采用受害者端 `Reader`（蓝图标）与攻击者端 `Tapper`（绿图标）双端架构；伪装应用及 SHA-256 包括意大利定制版 `Verifica Carta`（`2c6b914f9e27482152f704d3baea6c8030da859c9f5807be4e615680f93563a0`）、`SuperCard X`（`3f39044c146a9068d1a125e1fe7ffc3f2e029593b75610ef24611aadc0dec2de`）、`KingCard NFC`（`3fb91010b9b7bfc84cd0c1421df0c8c3017b5ecf26f2e7dadfe611f2a834330c`）；C2 域名 `api.kingcardnfc[.]com`、`api.kingnfc[.]com`、`api.payforce-x[.]com`；核心仅声明 `android.permission.NFC` 及基础权限，采用双向 TLS（mTLS）通信

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒银行告警短信引流与电话操纵调额（TOAD）

* **行为序列与强迫交互**：
  1. 攻击者通过 SMS 或 WhatsApp 向目标发送伪造银行安全警报，制造紧急恐慌氛围并诱导回拨指定电话，建立电话导向攻击投递（TOAD）会话。
  2. 通话中攻击者以重置或验证卡片为由，指导受害者打开正版手机银行 App 找回被遗忘的银行卡 PIN 码，并引导进入卡片设置解除借记卡或信用卡消费限额，为大额即时盗刷铺路。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 短信/WhatsApp 冒充银行安全警报，告知存在一笔可疑对外支付交易，催促收件人致电指定号码提出异议。
> * 通话中声称需对银行卡进行“重置（reset）”或“验证（verify）”，逐步引导受害者在手机银行 App 内查询 PIN 码并取消卡片消费限额。

#### 阶段 2：诱导侧载定制 `Reader` 应用并登录配对

* **行为序列与强迫交互**：
  1. 攻击者预先在 SuperCard X MaaS 平台创建会话账号，随后经 SMS 或 WhatsApp 发送下载链接，将恶意 `Reader` APK 伪装为安全工具或验卡应用（意大利定向版本命名为 `Verifica Carta` 并替换无害图标）。
  2. 受害者侧载安装并首次启动后，按通话指引输入攻击者提供的预设账号凭据登录（意大利定制版已移除界面“Register”注册按钮以简化流程、降低疑心），经中心化 C2 将受害者端 `Reader` 与攻击者端 `Tapper` 建立实时绑定。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 宣称所发安装包为用于核验银行卡的安全实用工具（如 `Verifica Carta`），要求安装并输入客服预先提供的账号密码完成登录验证。

#### 阶段 3：诱导贴卡与 mTLS 加密隧道实时捕获 NFC 数据

* **行为序列与强迫交互**：
  1. 攻击者在电话中指示受害者将实体借记卡或信用卡贴靠在已感染手机背面。
  2. `Reader` 调用 `android.permission.NFC` 静默读取实体卡通信数据，匹配内置的多组复位应答（ATR）参数，经由 HTTP 配合双向 TLS（mTLS）通道实时回传至 MaaS 中心化 C2。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 要求受害者将实体借记卡或信用卡贴近手机背面，以完成卡片安全验证。

#### 阶段 4：`Tapper` 端虚拟卡片模拟与 POS/ATM 即时盗刷

* **行为序列与强迫交互**：
  1. C2 将截获的 NFC 数据及对应 ATR 参数实时转发至攻击者/钱骡持有的第二台安卓设备上的 `Tapper` 应用。
  2. `Tapper` 据此模拟受害者实体卡片，结合此前套取的 PIN 码与已解除的限额，立即在意大利当地 POS 终端消费或在 ATM 机实施非接触式取现。该手法不依赖特定发卡行，且资金与商品可即时变现，规避传统银行转账的延迟风控窗口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **模块化双端与同源架构**：基于开源工具 `NFCGate` 演进并与 `NGate` 高度同源，将受害者端采集模块（`Reader`）与攻击者端模拟模块（`Tapper`）解耦，由 MaaS 中心化 C2 路由多分支流量。
* **ATR 映射与卡模拟**：`Reader` 内嵌包含多类卡片复位应答（Answer To Reset，ATR）参数的文件，采集时将匹配 ATR 随 NFC 数据一并中继给 `Tapper`，使其向 POS/ATM 终端伪装为合法实体卡。
* **极简权限规避查杀**：与常规多功能银行木马不同，不申请无障碍、短信拦截或覆盖层权限，Manifest 核心仅声明 `android.permission.NFC` 及基础权限，保持低行为指纹并大幅降低杀软检出率。
* **mTLS 双向认证防分析**：与 C2 通信强制校验客户端与服务端双向数字证书；未携带有效客户端证书的访问请求将被服务端以 `400 Bad Request` 拒绝并返回 `"No required SSL certificate was sent."`，提高逆向探测门槛。
* **区域定向重打包**：面向意大利活动的定制样本（如 `Verifica Carta`）移除了登录页 `Register` 按钮以及标准版中指向官方 Telegram 频道的溯源标识，以削弱归因并提升界面迷惑性。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SuperCard X: Exposing Chinese-speaker MaaS for NFC relay fraud operation - Cleafy](https://www.cleafy.com/cleafy-labs/supercardx-exposing-chinese-speaker-maas-for-nfc-relay-fraud-operation)
* [SuperCard X: Android malware uses NFC to steal credit cards - INCIBE-CERT](https://www.incibe.es/en/incibe-cert/publications/cybersecurity-highlights/supercard-x-android-malware-uses-nfc-steal-credit-cards)
* 本地真实样本总库归档（SHA-256 `3fb91010b9b7bfc84cd0c1421df0c8c3017b5ecf26f2e7dadfe611f2a834330c`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SuperCardX_3fb91010b9b7bfc84cd0c1421df0c8c3017b5ecf26f2e7dadfe611f2a834330c.zip`；静态特征：REQUEST_INSTALL_PACKAGES, NFC, FOREGROUND_SERVICE, CAMERA
