# [sample] Android 2025-01 BankBot 仿俄罗斯联邦储蓄银行 Сбербанк（设备管理员与内嵌 WebView 凭据注入实样）

* **攻击类型**：密码框诱导（Credential Phishing） · 仿冒下架银行客户端侧载、六项高敏权限集中索取、设备管理员防卸载与内嵌 WebView 俄储蓄银行凭据及短信 2FA 窃取
* **活跃时间与地区**：2025-01-13（MalwareBazaar 首次捕获） · 俄罗斯（定向仿冒俄罗斯联邦储蓄银行 Сбербанк / Sberbank，标签 `apk, BankBot, signed`） · 原旧档案未披露具体感染规模或涉案金额
* **涉事软件与样本**：伪装应用名 `Сбербанк`（Sberbank）；包名 `krep.itmtd.ywtjexf`（原始文件名 `krep.itmtd.ywtjexf-1.apk`，`824,755` 字节，`minSdk=8`）；恶意家族 `BankBot`（`BankBot-Sberbank`）；伪造乱码签名证书主体 `CN=Hjdhojk Lnckroko, OU=Cmdjde, O=Vaakyatcw, L=Apiewmqb, ST=Ryodhtsw, C=US`（SHA-256 `89 75 80 53 97 13 E4 20 39 B1 6C B6 87 81 B5 32 12 D5 F0 73 ED BC 20 9E 53 E3 7B CE 4E BD 73 0A`）；高危组件与权限：`BIND_DEVICE_ADMIN`（`DeviceAdmin=1` / `device_admin_lock`）、`SYSTEM_ALERT_WINDOW`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`AccessibilityNodeInfo` / `AccessibilityService`、`a11y_find_by_text`、`webview_js_interface`；提取特征 URL `hxxp://yandex[.]ru`；SHA-256 `9d767c41599325ccd0643d6f432b9075775a85c60df176a845605715be230263`；样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/BankBot-Sberbank_9d767c415993_9d767c41599325ccd0643d6f432b9075775a85c60df176a845605715be230263.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BankBot-Sberbank_9d767c41599325cc.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：利用正规商店下架痛点分发高仿“官方 Сбербанк”侧载安装包

* **行为序列与强迫交互**：
  1. 针对俄罗斯联邦储蓄银行（`Сбербанк` / Sberbank）官方应用因制裁自正规应用商店下架的背景，攻击者通过仿冒银行官网或社交群组渠道，分发伪装为“官方 `Сбербанк` 客户端”的恶意安装包 `krep.itmtd.ywtjexf-1.apk`。
  2. 受害者下载侧载该应用后，其桌面名称与绿色徽标高度仿冒 `Сбербанк`，掩盖其内部乱码包名（`krep.itmtd.ywtjexf`）与乱码自签名证书身份。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者通过仿冒官网与社交群组宣称分发“官方 `Сбербанк` 安装包”，诱导受害者侧载安装。

#### 阶段 2：批量索取六项高敏权限并激活设备管理员防卸载

* **行为序列与强迫交互**：
  1. 首次启动应用后，界面顶部展示 `Сбербанк` 绿色标志并弹出批量权限选择页，默认将“文件与媒体、短信、联系人、通话记录、日历、电话”全部六项高敏权限开关置于开启状态，诱导受害者点击右下角 `"Continue"` 一次性授予。
  2. 同时木马通过 `BIND_DEVICE_ADMIN`（`device_admin_lock`）激活设备管理员权限以锁定屏幕或阻断正常卸载操作，为后续持续监听与窃取短信验证码建立持久化驻留。
* **真实诱骗原话 / 界面文案**：

> **【批量权限选择界面文案（提取自本样本实测运行画面）】**
> * 页面标题：`"Choose what to allow Сбербанк to access"`（选择允许 Сбербанк 访问的内容）
> * 权限条目（均默认开启蓝色开关）：
>   * `"Files and media - access photos, media, and files on your device"`（文件与媒体 - 访问您设备上的照片、媒体和文件）
>   * `"SMS - send and view SMS messages"`（短信 - 发送和查看短信）
>   * `"Contacts - access your contacts"`（联系人 - 访问您的联系人）
>   * `"Call logs - read and write phone call log"`（通话记录 - 读取和写入通话记录）
>   * `"Calendar - access your calendar"`（日历 - 访问您的日历）
>   * `"Phone - make and manage phone calls"`（电话 - 拨打和管理电话）
> * 底部按钮：`"Cancel"`（取消） / `"Continue"`（继续）

![阶段 2 实景（本样本实测画面）：伪装 Сбербанк 的权限选择页面默认勾选文件与媒体、短信、联系人、通话记录、日历、电话六项敏感权限](../../assets/samples/android/9d767c415993_emu_step1.png)

#### 阶段 3：内嵌高仿 `Сбербанк Онлайн` WebView 登录页窃取凭据与 2FA 验证码

* **行为序列与强迫交互**：
  1. 该样本无需诱导受害者手动开启系统无障碍服务（主攻击链 `a11y=0`），而是直接凭借自身高仿启动界面，在内嵌 WebView（`webview_js_interface`，包内实测嵌入 7 份 HTML/JS 资产）中加载俄语版 `Сбербанк Онлайн`（Sberbank Online）钓鱼登录与注册页。
  2. 页面以绿色银行标识与手机注册提示引导受害者点击登录或注册按钮，输入银行卡号、账号及网银登录口令；同时结合已取得的短信权限（`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`）拦截银行下发的短信 2FA 验证码，完整盗取网银账户凭据。
* **真实诱骗原话 / 界面文案**：

> **【内嵌 WebView 高仿俄储蓄银行登录页俄语原话（提取自本样本包内实提画面）】**
> * 品牌名称：`"Сбербанк Онлайн"`（Sberbank Online）
> * 引导文案：`"Для доступа к счетам и картам зарегистрируйте свой телефон."`（要访问账户和银行卡，请注册您的手机。）
> * 登录按钮：`"ВОЙТИ В СБЕРБАНК ОНЛАЙН"`（登录 SBERBANK ONLINE）
> * 注册按钮：`"ЗАРЕГИСТРИРОВАТЬСЯ"`（注册）
> * 底部提示链接：`"Убедитесь, что у Вас подключена услуга \"Мобильный банк\""`（请确保您已开通“移动银行”服务）

![阶段 3 实景（本样本包内实提画面）：内嵌 WebView 渲染的高仿 Сбербанк Онлайн 俄语登录与手机注册钓鱼页面](../../assets/samples/android/9d767c415993_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **未加壳包体与内嵌钓鱼资产**：标准未加壳 APK（`824,755` 字节），内含 1 个未加壳 DEX（`949,844` 字节，无商用加壳特征），内嵌 HTML/JS 钓鱼页面资产 7 份。
* **银行品牌与乱码包名/证书直接冲突**：
  * 应用名 / 伪装目标：`Сбербанк`（俄罗斯联邦储蓄银行），但包名为无语义随机串 `krep.itmtd.ywtjexf`（`minSdk=8`）。
  * 签名证书主体全为随机乱码字符：
    ```text
    Common Name: Hjdhojk Lnckroko
    Organizational Unit: Cmdjde
    Organization: Vaakyatcw
    Locality: Apiewmqb
    State/Province: Ryodhtsw
    Country: US
    SHA-256: 89 75 80 53 97 13 E4 20 39 B1 6C B6 87 81 B5 32 12 D5 F0 73 ED BC 20 9E 53 E3 7B CE 4E BD 73 0A
    ```
* **Manifest 权限与 DEX 敏感行为命中**：
  * Manifest 声明 23–24 项权限（24 项功能权限表 / 23 项 Manifest 声明），包含 `BIND_DEVICE_ADMIN`（`DeviceAdmin=1`）、`SYSTEM_ALERT_WINDOW`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 以及 `AccessibilityNodeInfo` / `AccessibilityService` 类引用（主窃密链无需无障碍绑定，直接以应用内 WebView 注入实施钓鱼）。
  * DEX 高敏原语命中：`a11y_find_by_text`、`device_admin_lock`、`webview_js_interface`；静态提取特征 URL `hxxp://yandex[.]ru`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部权威网页报告链接（本篇为基于本地真实归档样本整理的分析档案，原始样本来源标注为 MalwareBazaar `apk, BankBot, signed` 标签归档）。
* **真实下载样本**：
  * SHA-256：`9d767c41599325ccd0643d6f432b9075775a85c60df176a845605715be230263`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/BankBot-Sberbank_9d767c415993_9d767c41599325ccd0643d6f432b9075775a85c60df176a845605715be230263.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BankBot-Sberbank_9d767c41599325cc.apk`
