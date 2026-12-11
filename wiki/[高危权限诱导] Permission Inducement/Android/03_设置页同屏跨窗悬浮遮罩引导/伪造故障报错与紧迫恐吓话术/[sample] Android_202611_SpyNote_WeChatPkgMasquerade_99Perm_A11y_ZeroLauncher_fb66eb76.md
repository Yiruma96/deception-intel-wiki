# [sample] Android 2026-11 SpyNote 冒充微信包名 com.tencent.mm（99 项高危权限 + 无障碍 + 零桌面图标自签实样）

* **攻击类型**：高危权限诱导 · 假冒国民通信应用（包名冒用）与无障碍服务（`AccessibilityService`）劫持（SpyNote / SpyMax 家族）
* **活跃时间与地区**：首次捕获日期 `2026-11-19` · 签名证书指向印度拉贾斯坦邦斋浦尔（`Jaipur, Rajeshthan, IN`） · 面向未安装官方微信或经第三方非商店渠道侧载应用的用户群体
* **涉事软件与样本**：
  * **伪装包名与载体**：冒用微信官方包名 `com.tencent.mm`（应用显示名留空 `app_name=""`，`Launchers=0` 零桌面入口，`targetSdk=28`，`minSdk=16`）
  * **恶意家族与原始文件**：`SpyNote-WeChatMasq`（归一化家族 `SpyNote / SpyMax`）；原始交付文件 `1fbbfe2445e449138d3ed1d300917b30.apk`（`3,104,602` 字节，情报标签 `apk, signed, Spynote`）
  * **签名证书**：`META-INF/CERT.RSA`；主体 `CN=ASTRA, OU=Hello oe, O=Boos, L=Jaipur, ST=Rajeshthan, C=IN`；证书 SHA-256 `A6 46 C3 19 46 9A DD 12 71 41 C0 4F 86 9B A7 EB 2A A2 85 F7 59 C2 44 32 20 4C 3A CD 76 82 3F 38`
  * **高危权限与组件**：总计声明 99 项权限（实测 Manifest 命中 `BIND_ACCESSIBILITY_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`WRITE_SETTINGS` 等）；关键组件 `Accessibility=1`（声明 `AccessibilityService`）、`DeviceAdmin=0`、`NotificationListener=0`、`VpnService=0`、`HCE_NFC=0`、`Launchers=0`
  * **SHA-256**：`fb66eb769214cbfa179ad5ef967666df63c78c69464d99a125d911e11d13cfe3`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyNote-WeChatMasq_fb66eb769214_fb66eb769214cbfa179ad5ef967666df63c78c69464d99a125d911e11d13cfe3.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote-WeChatMasq_fb66eb769214cbfa.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（第三方渠道冒名投递）

* **行为序列与强迫交互**：
  1. 针对未安装官方微信或习惯通过第三方分发渠道获取安装包的移动端用户，攻击者将恶意 APK 直接冒用国民级通信软件微信的官方包名 `com.tencent.mm` 进行打包。
  2. 恶意安装包伪装成假微信客户端或更新包，通过非官方商店分发渠道诱导受害者下载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导进入与安装侧载（无桌面图标静默落地）

* **行为序列与强迫交互**：
  1. 受害者点击侧载该 APK（包名 `com.tencent.mm`，`targetSdk=28`、`minSdk=16`）；由于签名证书为印度斋浦尔自签串（`CN=ASTRA, OU=Hello oe, O=Boos, L=Jaipur, ST=Rajeshthan, C=IN`），仅能在未安装正版腾讯微信或允许第三方自签覆盖的环境下完成安装。
  2. 安装完成后，样本故意将应用显示名留空（`app_name=""`）且未配置桌面启动器入口（`Launchers=0`），在系统桌面完全隐藏图标以降低受害者察觉概率。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与权限授权（跨窗通知叠加催权与后台保活）

* **行为序列与强迫交互**：
  1. 启动后，恶意程序采取假冒社交通讯修复、查看消息或恢复连接的诱导模式，弹出前置阻断对话框，迫使用户点击确认按钮跳转至 Android 系统「无障碍（Accessibility）」设置页。
  2. 在用户进入系统无障碍列表页后，攻击界面采用跨窗文本分离与并发压栈策略：在系统设置页顶部叠加显示催权通知/悬浮卡片，持续阻断返回操作，引导用户找到对应服务项开启 `AccessibilityService`，并同步弹窗索要后台常驻运行权限，获权后即可实施黑屏遮罩与防撤权驻留。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（假冒通讯修复与跨窗催权）】**
> * 以假冒社交通讯修复、查看消息或恢复通讯连接为借口，迫使用户点击确认进入系统无障碍设置页，并在系统设置页上方叠加催权提示以持续阻断返回。
>
> **【同类机制行为序列参照界面文案（图 1：`Action Required ( 1/2 )` 前置阻断弹窗）】**
> * `"Action Required ( 1/2 )"`（需要操作 (1/2)）
> * `"To install you must turn on the accessibility service for \"Voicemail\"."`（要完成安装，您必须为“Voicemail”开启无障碍服务。）
> * `"Click \"OK\" to go to the settings and then scroll until you find \"Voicemail\" and click to turn on the accessibility service."`（点击“OK”前往设置，然后向下滚动找到“Voicemail”并点击开启无障碍服务。）
> * `"If you do not find it click on \"Downloaded / Installed services\" and then click on \"Voicemail\"."`（如果未找到，请点击“Downloaded / Installed services”，然后点击“Voicemail”。）
>
> **【同类机制行为序列参照界面文案（图 2：系统设置页顶部叠加通知与后台常驻请求）】**
> * `"Update"` / `"Attention required"`（更新 / 需要注意）
> * `"Let app always run in background? Allowing Install-app to always run in the background may reduce battery life. You can change this later from Settings > Apps & notifications."`（允许应用始终在后台运行？允许 Install-app 始终在后台运行可能会缩短电池续航。您稍后可在“设置 > 应用和通知”中更改。）

![阶段 3 实景（同机制行为序列参照）：Voicemail 界面上弹出白色 "Action Required ( 1/2 )" 前置阻断弹窗，诱导点击 OK 前往设置开启无障碍服务](../../../../assets/samples/android/36158735c544_emu_step1.png)

![阶段 3 实景（同机制行为序列参照）：系统无障碍列表页顶部并发叠加 "Update / Attention required" 通知卡片，中央弹出 "Let app always run in background?" 后台常驻请求框](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 4：窃密、盗刷与收割（99 项高权全面监控与 OTP 截获）

* **行为序列与强迫交互**：
  1. 在获得 `BIND_ACCESSIBILITY_SERVICE` 权限与后台常驻能力后，恶意程序依托零桌面图标隐身状态持续在后台运行。
  2. 结合 Manifest 声明的 99 项权限（含 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`QUERY_ALL_PACKAGES`、`REQUEST_INSTALL_PACKAGES`、`WRITE_SETTINGS` 等），全面监控受害者设备上的聊天记录、屏幕内容（录屏）、通话情况并拦截/窃取短信 OTP 验证码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **包名冒用与证书主体矛盾**：样本直接将 `package` 设为腾讯微信官方包名 `com.tencent.mm`（`targetSdk=28`、`minSdk=16`），却将应用显示名留空且设置 `Launchers=0`。其签名证书文件为 `META-INF/CERT.RSA`，归档解析证书主体为印度斋浦尔自签信息 `CN=ASTRA, OU=Hello oe, O=Boos, L=Jaipur, ST=Rajeshthan, C=IN`（SHA-256：`A6 46 C3 19 46 9A DD 12 71 41 C0 4F 86 9B A7 EB 2A A2 85 F7 59 C2 44 32 20 4C 3A CD 76 82 3F 38`），与正版微信发行证书完全不符。
* **极限权限面与无障碍绑定**：归档元数据记录其累计声明高达 99 项系统与隐私权限；对落盘 APK 进行静态字节核验，Manifest 明文命中 `BIND_ACCESSIBILITY_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`WRITE_SETTINGS` 等高敏权限及 `AccessibilityService` 组件声明，字符串命中 `"login"`。
* **零 DEX 打包隐藏形态（Zero-DEX Packaging）**：该 3,104,602 字节 APK 压缩包内包含 714 个条目，但静态解压显示 `dex_count=0` 且 `so_files` 为空，未在根目录暴露明文 `classes.dex`，导致常规仅针对未加壳 DEX 字节码的静态反编译链路无法直接还原其完整运行期指令。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇为本地在野捕获单包实样逆向分析档案，关联背景事件：`[事件] CraxsRAT（SpyMax）东南亚假外卖快递App 5分钟窃密木马`）
* **真实下载样本**：
  * 情报来源：`live_malwarebazaar`（首次捕获日期 `2026-11-19`，情报标签 `apk, signed, Spynote`）
  * 完整 SHA-256：`fb66eb769214cbfa179ad5ef967666df63c78c69464d99a125d911e11d13cfe3`
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyNote-WeChatMasq_fb66eb769214_fb66eb769214cbfa179ad5ef967666df63c78c69464d99a125d911e11d13cfe3.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote-WeChatMasq_fb66eb769214cbfa.apk`
