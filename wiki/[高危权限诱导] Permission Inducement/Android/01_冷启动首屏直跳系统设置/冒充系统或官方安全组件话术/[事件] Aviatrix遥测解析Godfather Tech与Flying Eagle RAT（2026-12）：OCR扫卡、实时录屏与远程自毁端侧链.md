# [事件] Aviatrix遥测解析Godfather Tech与Flying Eagle RAT（2026-12）：OCR扫卡、实时录屏与远程自毁端侧链

* **攻击类型**：商业化 Android 远控银行木马（MaaS）· 伪装应用侧载 + 无障碍/设备管理器提权 + 覆盖层窃密 + AI 短信财富画像 + 远程自毁反取证
* **活跃时间与地区**：2026 年 11 月（CloudSEK 披露，Aviatrix 于 2026 年 11 月 30 日发布遥测分析） · 全球 **56 个国家**（覆盖美欧及亚太银行与加密资产用户） · 针对 **182 家银行**（含 JPMorgan、HSBC、Barclays、Lloyds、BNP Paribas、Deutsche Bank 等）及 **38 个加密货币与支付平台**（含 Visa 网络应用、UnionPay、Alipay、WeChatPay、Cash App、Binance、Coinbase、MetaMask、Trust Wallet 等）；在 Telegram 拥有超过 **1,000 名订阅者**，潜在累计金融风险敞口被评估在**数亿美元**量级
* **涉事软件与样本**：恶意家族 **Godfather Tech**（基于泄露并分叉演进的 **Flying Eagle RAT** 框架构建）；伪装应用涵盖 Google Chrome、Google Play、银联（UnionPay）、TradingView、政务服务应用以及成人、约会、流媒体与赌博主题应用；披露 C2 域名 `a2.xlopz[.]cn` 及关联大语言模型（LLM）API 外联接口；涉及高危权限包括无障碍服务（Accessibility Service）、设备管理器（Device Administrator）、短信（SMS）、通知（Notification）、相册/存储（Photos/Storage）、屏幕捕获（Screen Capture）、键盘记录（Keylogging）、定位（Location）、录音（Audio Recording）、通讯录（Contacts）及厂商自启动权限；原文未披露样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商业化木马定制与多题材侧载引流

* **行为序列与强迫交互**：
  1. 攻击者通过 Telegram 频道（订阅者超 1,000 人）获取商业化销售的 Godfather Tech 工具包（含基于 Flying Eagle RAT 代码库的 APK 生成器、源码与部署服务）。
  2. 利用 APK 生成器定制应用名称与图标，将恶意载荷伪装为 Google Chrome、Google Play、UnionPay、TradingView、政务服务应用，或成人、约会、流媒体及赌博主题应用以降低受害者戒心。
  3. 通过 Telegram 频道与欺诈网站分发伪装 APK，诱导受害者在 Android 端侧完成侧载安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：高危权限诱导、厂商自启动提权与反卸载巩固

* **行为序列与强迫交互**：
  1. 应用安装启动后，通过社工界面诱导受害者授予无障碍服务（Accessibility Service）、短信、通知、相册存储与设备管理器（Device Administrator）权限。
  2. 滥用无障碍服务与各手机厂商特定的自启动权限提升端侧实际控制能力，同时隐藏自身应用图标、关闭系统电池优化限制并主动抵抗卸载操作，确保持久驻留后台。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端侧全量窃密、相册 OCR 扫卡与 LLM 受害者财富画像

* **行为序列与强迫交互**：
  1. 木马在后台持续采集受害者的通讯录、键盘输入记录、环境录音与完整短信历史。
  2. 对设备本地相册存储执行基于 OCR 的图像扫描识别，自动提取受害者留存的银行卡照片与政府签发的身份证件图像。
  3. 控制端将截获的受害者短信内容经出站链路路由至大语言模型（LLM）进行分析，自动评估受害者的资产与财富水平，从而在大量感染设备中筛选并优先排序高净值目标（VIP Targets）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：实时屏幕推流、定向假覆盖窃密与生物活体视频劫持

* **行为序列与强迫交互**：
  1. 针对被优先标记的高价值目标，C2 面板下发指令开启实时屏幕推流（Live Screen Streaming）与远程控制，便于操作员同步观察受害者操作。
  2. 结合目标设备已安装应用（覆盖 182 家银行与 38 家加密及支付平台），在关键交互节点动态投递高仿假覆盖层（Fake Overlay），窃取网银登录凭据、锁屏 PIN 码、支付卡号与加密货币钱包助记词/私钥。
  3. 同步在后台静默拦截短信 OTP 与 2FA 验证码，并调用摄像头录制受害者面部活体视频（Liveness Video），用于绕过银行移动端的人脸识别生物核验控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 5：资金盗转收割与远程 `destroy` 指令自毁清痕

* **行为序列与强迫交互**：
  1. 攻击者利用窃取的凭据、OTP 验证码、OCR 证件/卡信息及活体视频完成端上欺诈转账、账户接管与加密资产洗劫。
  2. 得手后或为规避端侧取证追踪，C2 向受控终端下发远程 `destroy`（销毁）指令擦除恶意应用痕迹，增加事后溯源与证据固定难度。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Godfather Tech Android Malware Targets 182 Banks with AI Victim Profiling (2026) - Aviatrix](https://aviatrix.ai/threat-research-center/android-malware-targets-182-banks-ai-godfather-tech-2026)
