# [事件] NFC欺诈幽灵NFUPay与PhantomCard与DevilNFC霸屏贴卡中继

* **攻击类型**：密码框诱导（Android 仿冒银行安全/保护工具贴卡验证 + 银行卡 PIN 窃取 + Kiosk 霸屏锁死与 NFC HCE 实时 APDU 中继盗刷）
* **活跃时间与地区**：2024 年 11 月至 2026 年 5 月持续活跃（76 个 `NFU Pay` 关联样本中，2025 年 8–10 月集中产出 45 个占比 59.2%，2025 年 9 月单月达峰值 22 个占 28.9%）；波及中国大陆（深圳、全国多地涉老年人案件）、巴西（`PhantomCard`）及欧洲/拉美（西班牙语系 `DevilNFC`、巴西葡语系 `NFCMultiPay`）
* **涉事软件与样本**：
  * **NFU Pay MaaS 生态及中国区定制版「NFC 欺诈幽灵（NFC-Ghost）」**：应用名包括 `中际·2‧3`（嵌入零宽字符）、`NFU`、`T4`、`鲲鹏支付`、`鲲鹏NFC`、`云联`、`e认证`、`NfX-7`、`EQUIPE GHOST`、`Lightning NFC`；包名包括 `nfc.share.nfcshare`、`com.nfupay666.rc` 及随机化三段包名 `sckfkndjdrzays.cezqfefjwxkqrgd.sioivedygyuhq`；Telegram 客服 `@nfupay666`；C2 为 `https://www.zjshare[.]xyz/zj/api/`（2025-11-27 注册，IP `185.106[.]176.32`）、WebSocket `ws://185.106[.]176.32:8091/`；已知 MD5：`07a8dcccfc3c5496423923a0033dbe11`、`45902fa3f8879a18c97b12fbb186e196`、`49961202edb37c093201b71907f742d4`、`8017741d7840cb9d6a322de44771a1d3`、`8abdc38030d6686588f9a491e2a93957`、`ff54db962a351d853c551b258dbcc30e`
  * **巴西定制版 `PhantomCard`（地下宣传名 `GHOST NFC CARD`）**：分发者 `"Go1ano developer"`（后将售卖权转交 `"Pegasus Team"`），伪装应用 `Proteção Cartões`（“卡片保护”），包名 `com.nfupay.s145`（本地实样 SHA-256: `a78ab0c38fc97406727e48f0eb5a803b1edb9da4a39e613f013b3c5b4736262f` · 样本总库 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/PhantomCard_a78ab0c38fc97406.apk`，后端端点 `hxxp://154[.]205[.]156[.]112//baxi/b/?step=cartao-aproximado`）与 `com.rc888.baxi.English`（SHA-256: `cb10953f39723427d697d06550fae2a330d7fff8fc42e034821e4a4c55f5a667`）
  * **欧洲/拉美独立演化分支**：
    * **`DevilNFC`**（西班牙语归因）：包名 `com.devilnfc.reader`，MD5 `caa5e8cf3275339d251210072ebe88c2`，C2 `nfcrackatm[.]com`、`spicynagets[.]shop`
    * **`NFCMultiPay`**（巴西葡语核心、内嵌简体中文残留注释的独立分支）：MD5 `35dd9c3a56e88a39bf6c8fdad46b0398`、`9d19527aeb4cabfb40bbaea6d73b5ff0`，C2 IP `185.203.116[.]18`、`47.253.167[.]219`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社工电话恐吓、仿冒商店页与跨区域 MaaS 分发

* **行为序列与强迫交互**：
  1. **中国大陆线（深圳反诈中心披露典型案例）**：2025 年 6 月前后，深圳市一位 70 岁老年受害人接到冒充“抖音客服”的诈骗电话，对方以“已开通会员直播服务且每月将高额扣费”制造恐慌，并结合屏幕共享软件远程操控诱导下一步下载。
  2. **巴西线（`PhantomCard`）**：2025 年 7–8 月，巴西“序列经销商”`"Go1ano developer"` 向中文背景的 `NFU Pay` MaaS 采购定制版本，打造高度仿冒 Google Play 的钓鱼着陆页，伪装成银行卡防盗应用 `Proteção Cartões`（“卡片保护”），并在商店页伪造五星好评以打消受害者疑虑。
  3. **欧洲线（`DevilNFC` 与 `NFCMultiPay`）**：2026 年 3 月 Cleafy 应急响应捕获的 `DevilNFC` 案例中，攻击者通过短信或 WhatsApp 发送钓鱼消息，将受害者导向仿冒 Google Play 商店的着陆页，把恶意 APK 伪装成西班牙某银行的“强制安全更新”；`NFCMultiPay` 则直接通过电话或即时通讯联系受害者，并预先在后台生成一次性连接 PIN。
* **真实诱骗原话 / 界面文案**：

> **【冒充平台客服扣费恐吓话术（中国深圳案例）】**
> * 「您开通了会员直播服务，不取消每月扣800元！」
>
> **【仿冒 Google Play 商店页面虚假好评文案（巴西 `PhantomCard`）】**
> * `"Excellent! I received a suspicious activity warning that turned out to be a scam attempt. I was able to act immediately and avoid any losses. I recommend it to everyone who uses a card on a daily basis."`（“太棒了！我收到一条可疑活动警告，结果确实是诈骗企图。我立即采取行动避免了任何损失。我推荐所有日常用卡的人都使用这款应用。”）

![阶段 1 实景（报告原图）：NFU Pay /「中际蓝风」家族 76 个样本的证书签名时间线分布，2025 年 8 月至 10 月进入高发投放期](../../../assets/report_screenshots/p2_cred/www-secrss-com-54792be1ea_fa854569.png)

#### 阶段 2：极简权限侧载安装与零宽字符/双端模式隐蔽伪装

* **行为序列与强迫交互**：
  1. **最小权限规避策略**：`NFU Pay`（「NFC 欺诈幽灵」）与 `PhantomCard` 均刻意放弃传统银行木马常申领的 `BIND_ACCESSIBILITY_SERVICE`、短信拦截或通讯录权限，仅请求实现核心通信与读卡所需的极简权限（如中国区定制版仅 5 项权限并声明 `android.hardware.nfc` 与 `android.hardware.nfc.hce` 硬件特性），大幅降低安装时的用户警觉与杀毒软件静态检出率；`NFCMultiPay` 读卡端甚至仅声明 `android.permission.NFC`。
  2. **零宽字符与随机包名混淆**：中国区「NFC 欺诈幽灵」在包名采用随机三段字母，并在 `android:label` 应用名（显示为 `中际·2‧3`）中混入大量 `U+200D`、`U+200C`、`U+200B`、`U+2060` 等零宽不可见字符干扰自动化分析与黑名单匹配。
  3. **深圳案件落盘软件**：70 岁受害者在对方指示下侧载安装了名为「`e认证`」「`NfX-7`」等陌生应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段安装界面的额外诱骗文案（`PhantomCard` 商店页与图标伪装见阶段 1）。

#### 阶段 3：霸屏锁死 / 话术强迫贴卡保持与密码框窃取 PIN

* **行为序列与强迫交互**：
  1. **国内与同源 `NFU Pay` 贴卡引导**：在深圳案例中，老人按指令将实体银行卡紧贴手机背面保持 **3 分钟**；在启明星辰 ADLab 披露的「中际·2‧3」样本中，同一应用集成「发送端」（受害者手机读卡）与「接收端」（同伙 POS/ATM 端），登录时切换至发送端模式即可开始通过 ISO 14443 捕获 APDU。
  2. **巴西 `PhantomCard` 递进式贴卡与 PIN 密码框**：应用启动后先要求贴卡，检测到 EMV 卡片后提示保持不动，紧接着弹出密码框要求输入 4 位或 6 位银行卡交易密码以“确认安全验证”，最后显示假银行同步进度条拖延时间。
  3. **欧洲 `DevilNFC` Kiosk 霸屏锁死与故意报错拖延**：`DevilNFC` 启动后立刻进入 Android **Kiosk Mode**（`KioskActivity` 隐藏系统 UI 并用空回调覆盖硬件返回键），将受害者死锁在 C2 动态下发的西班牙语仿冒银行页面中无法退出；首次贴卡后渲染假验证弹窗索要 4 位银行卡 PIN（并可再弹窗套取网银密码），随后**故意触发一次验证失败报错，要求受害者再贴卡保持 10 秒**，以强行拉长中继交易窗口；同时 `SmsPermissionManager` 后台静默轮询拦截银行短信 OTP。
  4. **巴西 `NFCMultiPay` 电话协同连接 PIN**：攻击者在通话中口头告知受害者一组“连接 PIN”，引导其在仿冒银行界面输入连接 PIN 建立会话，再按引导贴卡并输入银行卡交易 PIN。
* **真实诱骗原话 / 界面文案**：

> **【`PhantomCard`（`Proteção Cartões`）四步递进式贴卡与索密界面文案（葡语原文经 ThreatFabric 译为英文）】**
> * 引导贴卡：`"Tap your card. Place your card on the back of your phone to begin the verification process."`（“轻触银行卡。请将银行卡贴在手机背面以开始验证流程。”）
> * 检卡保持：`"Card Detected! Keep the card nearby until authentication is complete."`（“已检测到卡片！请在认证完成前保持卡片靠近手机。”）
> * 密码框索要 PIN：`"Enter your password. For security reasons, enter your 4-digit password to confirm verification. Is your password 6 digits long? Activate the option below to enter 6 digits."`（“请输入您的密码。出于安全原因，请输入 4 位密码确认验证。如果您的密码是 6 位，请激活下方选项以输入 6 位密码。”）
> * 假同步拖延态：`".. Your card is being verified, please wait for the process to complete. Synchronizing with the bank... Verifying security..."`（“……您的卡片正在验证中，请等待流程完成。正在与银行同步……正在进行安全验证……”）
>
> **【`中际·2‧3` 端内界面文案（ADLab 截图）】**
> * 界面标语：「中际·2‧3」「安全便捷的支付体验」「发送端」「接收端」
>
> **【原文转述话术（`DevilNFC` 假报错拖延策略）】**
> * `DevilNFC` 在首次贴卡并收集 4 位卡 PIN 后，会故意抛出一次虚假验证错误提示，指令受害者重新将卡片贴靠手机并额外保持 10 秒钟，以确保异地中继交易彻底完成。

![阶段 3 实景（报告原图）：NFU Pay 中国区定制样本「中际·2‧3」登录界面，单应用内集成「发送端」与「接收端」模式切换](../../../assets/report_screenshots/p2_cred/www-secrss-com-54792be1ea_fc6487c8.png)

#### 阶段 4：毫秒级 APDU 双向中继、无卡异地 POS 刷空与 ATM 取现

* **行为序列与强迫交互**：
  1. **EMV 芯片数据毫秒级中继**：受害者手机通过 `IsoDep` 向实体银行卡发送 `SELECT 2PAY.SYS.DDF01` 等 APDU 指令，并将卡片响应经 WebSocket（`NFU Pay` / `zjshare[.]xyz`）、原始 TCP Socket + Protocol Buffers（`DevilNFC`）或 MQTT / HTTPS REST（`NFCMultiPay`）实时转发至异地攻击者持有的“接收端”手机。
  2. **接收端卡片模拟与双通道盗刷**：
     * `NFU Pay` 接收端通过 `HostApduService`（`EmulationService`）注册 `2PAY.SYS.DDF01` PPSE 标识符接管整场 NFC 交易会话；
     * `DevilNFC` 采用 **Dual-Role APK** 架构，在攻击者 Root 设备上通过 Xposed Hook 系统进程 `com.android.nfc` 中的 `HostEmulationManager.findSelectAid()`，将任意支付 AID 重映射至占位符 `F0010203040506` 并调用 `libnfcgate.so` 模拟真实卡片；
     * `NFCMultiPay`（MQTT 版）将受害者卡 PIN、PAN 后四位与卡品牌以 `retain=true` 持久发布至 `nfc/relay/<pin>/card_ready` 主题，供接收端随时重连提取。
  3. **现场套现与洗钱**：深圳 70 岁老人银行卡在贴卡 3 分钟内被境外 POS 机刷空全部积蓄；欧洲与巴西案件中，攻击者结合窃得的交易 PIN 直接在 ATM 无卡取现或在商户 POS 机完成高额非接触式刷卡（`NFU Pay` 客户端还可直接从 APDU 流中按 ISO 4217 标准解析交易金额与币种供后台实时监控）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的额外话术。

![阶段 4 实景（报告原图）：「中际·2‧3」后端管理控制面板（zjshare.xyz/zj/admin/login），复用开源 bluewind-boot 框架并支持密码、手机短信与企业微信登录](../../../assets/report_screenshots/p2_cred/www-secrss-com-54792be1ea_fe5bfbf2.png)

---


![阶段 2 实景（同行为序列真实系统/机制界面参照）：金融支付场景中注入的通用银行卡信息 WebView 表单参照，显示「Enter card details」标题、主流卡组织图标、Card number 输入框与 Continue 按钮](../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

### 真实样本静态逆向与代码对抗特征

* **`NFU Pay`（「NFC 欺诈幽灵」）核心组件与 `NPStringFog` 字符串加密（启明星辰 ADLab 逆向）**：
  * **包结构与核心类**：主包 `nfc.share.nfcshare` 下包含 `service` 子包（`EmulationService.java`、`MqttService.java`）与 `model` 子包（`MqttChannel.java`、`NfcInfo.java`、`WSMessage.java`、`CardInfo.java`）。
  * **8 路复用 WebSocket 通道（`MqttChannel` 枚举）**：`FETCH_CHANNEL`、`SEND_CHANNEL`、`LOG_CHANNEL`、`CARD_INFO_CHANNEL`、`CARD_REMOVED`、`NOTIFICATION_CHANNEL`、`ANSWER_CHANNEL`、`OFFLINE_CHANNEL`。
  * **HCE 异步中继核心逻辑**：`EmulationService` 继承 `HostApduService`，声明 `android.nfc.cardemulation.category.PAYMENT`、`android.permission.BIND_NFC_SERVICE` 与 `foregroundServiceType=0x10`；`processCommandApdu` 将字节数组转为十六进制字符串后推入 `FETCH_CHANNEL` 并返回 `null`（采用异步回调 `sendResponseApdu` 返回卡片响应，异常时返回 ISO 7816-4 错误码 `6F00`）。
  * **字符串加密（`NPStringFog.java`）**：采用 HEX 解码 + 硬编码密钥 `"npmanager"` 逐字节循环 XOR 解密，并将 `$-sxg-$` 替换为反斜杠；解密后可还原 `https://www.zjshare[.]xyz/zj/api/user_login`、`/user_config`、`/user_logout` 与 `ws://185.106[.]176.32:8091/`。
  * **零宽字符应用名混淆**：`AndroidManifest.xml` 中 `android:label` 在 `中际·2‧3` 字符间插入 `U+200D`（ZWJ）、`U+200C`（ZWNJ）、`U+200B`（ZWSP）与 `U+2060`（WJ），扰乱字符串匹配与自动化分析系统解析。
* **`PhantomCard`（`com.nfupay.s145` · `a78ab0c3`）代码与本地实样特征**：
  * **EMV PSE 选择指令**：使用 `scuba_smartcards` 库向 ISO-DEP 卡片发送 `00A404000E325041592E5359532E444446303100`（`SELECT 2PAY.SYS.DDF01`）。
  * **本地实样实测（`a78ab0c38fc97406727e48f0eb5a803b1edb9da4a39e613f013b3c5b4736262f`）**：约 2.2 MB、763 个条目、单 `classes.dex`；清单声明 `BIND_NFC_SERVICE`、`NFC`、`NFC_PREFERRED_PAYMENT_INFO`、`DUMP` 等权限；签发随机自签证书 `CN=FSHK, OU=KLFJ, O=JKLJFK, L=JKFJKK, ST=JKFJK`（`2025-07-26`）；字符串含 `password`、`login`、`bank`、`webview` 及后端端点 `hxxp://154[.]205[.]156[.]112//baxi/b/?step=cartao-aproximado`。
* **`DevilNFC` 与 `NFCMultiPay` 对抗特征（Cleafy Labs 逆向）**：
  * **`DevilNFC` Kiosk 锁死与双栖 Hook**：`KioskActivity` 隐藏系统 UI 并置空硬件返回键；Xposed 模块在攻击者 Root 端注入 `com.android.nfc` 进程并加载 `libnfcgate.so`，Hook `HostEmulationManager.findSelectAid()` 将所有支付 AID 重定向至 `hce.xml` 中的占位 AID `F0010203040506`；APDU 经 Protobuf 四态状态机（`OP_SYN`、`OP_ACK`、`OP_PSH`、`OP_FIN`）在 `TCP_NODELAY` 套接字上高速转发；卡 PIN 同时明文 POST 至 `api_pin.php` 与硬编码 Telegram Bot。
  * **`NFCMultiPay` 传输演进与多语种痕迹**：早期使用 `/api/nfc/check-pin`、`/api/nfc/poll/<pin>`、`/api/nfc/publish` REST 轮询，新版切换为 TCP 1883 端口 MQTT（多阶段 AES/CBC + XOR 加密 Broker 主机名），主题 `nfc/relay/<pin>/apdu_request` 与 `nfc/relay/<pin>/apdu_response`；核心中继函数残留简体中文开发注释（后续版本被替换为英文），外围诊断日志呈现 LLM 生成特征（emoji 分类指标 + ASCII 制表框）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [启明星辰 ADLab（安全内参）：警惕“NFC 欺诈幽灵”——针对中国区用户的 NFC 中继攻击及恶意软件深度分析 (2026-01-23)](https://www.secrss.com/articles/87289)
  * [ThreatFabric: PhantomCard — New NFC-Driven Android Malware Emerging in Brazil (2025-08-14)](https://www.threatfabric.com/blogs/phantomcard-new-nfc-driven-android-malware-emerging-in-brazil)
  * [Cleafy Labs: NFC Relay Goes Local — DevilNFC & NFCMultiPay Analysis (2026-05-18)](https://www.cleafy.com/cleafy-labs/nfc-relay-goes-local-how-ai-is-accelerating-a-new-wave-of-independent-malware-developers)
  * [深圳反诈中心：新型“贴卡盗刷”骗局（`e认证`、`NfX-7`）瞄准老年人 (2025-06-10)](http://ga.sz.gov.cn/gkmlpt/content/12/12220/post_12220465.html?jump=true)
* **真实下载样本**：
  * `PhantomCard`（`Proteção Cartões` / `com.nfupay.s145` · 来源池: `MalwareBazaar / ThreatFabric`）| 完整 SHA-256: `a78ab0c38fc97406727e48f0eb5a803b1edb9da4a39e613f013b3c5b4736262f` | 本地路径: `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/PhantomCard_a78ab0c38fc9_a78ab0c38fc97406727e48f0eb5a803b1edb9da4a39e613f013b3c5b4736262f.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/PhantomCard_a78ab0c38fc97406.apk`
* **权威网页报告**：本篇为基于本地实测样本（来源标记 MalwareBazaar / ThreatFabric）整理的独立逆向剖析档案，未附外部网页报告链接。
* 本地样本总库路径：
* `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/PhantomCard_a78ab0c38fc9_a78ab0c38fc97406727e48f0eb5a803b1edb9da4a39e613f013b3c5b4736262f.zip`
* `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/PhantomCard_a78ab0c38fc97406.apk`
