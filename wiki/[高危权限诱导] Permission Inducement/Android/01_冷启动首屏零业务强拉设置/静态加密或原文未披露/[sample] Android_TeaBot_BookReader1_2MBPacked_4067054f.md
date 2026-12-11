# [sample] Android_TeaBot_BookReader1_2MBPacked_4067054f（TeaBot 电子书阅读器马甲 BookReader：1.2 MB 加密载荷与随机化组件无障碍窃密实样）

* **攻击类型**：密码框诱导 · 伪装为电子书阅读器工具的 Android 银行木马（借无障碍服务与加密二阶段载荷实施目标网银 WebView 覆盖层窃密及短信验证码拦截）
* **活跃时间与地区**：2022 年（MalwareBazaar 归档） · 面向 Android 移动端用户 · 关联定量指标为单包实样 `2,982,939` 字节（约 2.98 MB），内含约 `1.2 MB`（`1,208,660` 字节）高熵加密载荷 `assets/dAW.json` 及 1 个主 `classes.dex`（APK 共 `123` 个条目）
* **涉事软件与样本**：
  * **伪装应用与标识**：桌面显示名 `BookReader` · 包名 `trust.royal.vibrant`（`targetSdkVersion=30`） · 所属恶意家族 `TeaBot (Anatsa)`
  * **签名证书主题**：泄露的 AOSP 测试密钥（`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California`）
  * **高危权限与关键组件**：`AndroidManifest.xml` 声明 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 等 25 项以上权限；无障碍服务组件 `month.inmate.setup.FkaANaoAwiNapL2`（配置文件 `res/xml/acsssyseryesyse.xml` 未设置 `android:description` 与 `android:settingsActivity`）、入口 `month.inmate.setup.FkaANaoAwiNapL9`、注入页 `inject.FkaANaoAwiNapL10`、高优先级短信接收器 `FkaANaoAwiNapL14`（`priority=999`）及保活广播接收器 `FkaANaoAwiNapL15`
  * **样本哈希**：SHA-256 `4067054f202cc8e87557915783d4468b54985c5cc7b0b57df98ffbb106475196`
  * **本地归档路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/TeaBot-Anatsa_4067054f202cc8e8.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与伪装分发

* **行为序列与强迫交互**：
  1. 攻击者将木马包装为低敏感度的阅读工具应用 `BookReader`（包名 `trust.royal.vibrant`），使用泄露的 AOSP 公开测试签名证书签发安装包并投放分发。
  2. 该样本将全部实际业务与界面引导代码从明文 `classes.dex` 抽离，隐藏在 `assets/dAW.json`（`1,208,660` 字节高熵加密载荷）中；冷启动由唯一 `LAUNCHER` 入口 `month.inmate.setup.FkaANaoAwiNapL9` 拉起，在运行期调用原生库 `assets/arm64-v8a/libsm_mq.so` 解密执行二阶段载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：端内环境探测与隐匿加载

* **行为序列与强迫交互**：
  1. 二阶段载荷运行时先进行反虚拟机/模拟器环境检查（检测 `Build.BOARD`、`Build.MANUFACTURER` 及常见模拟器特征文件），通过校验后才解密并动态构建前端引导界面。
  2. 主清单声明多个 `android:label` 为空字符串或无意义随机字符串（如 `zroedypdagjjuhjrmcferohxeud`、`xbuierbki`）的无标题栏 Activity，以及配置了 `excludeFromRecents=true`、`singleTask` 与 `Theme.NoTitleBar` 的注入组件 `inject.FkaANaoAwiNapL10`，用于在任务栈无痕压栈呈现引导或覆盖窗口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：诱导开启无障碍服务与隐去用途说明

* **行为序列与强迫交互**：
  1. 解密载荷拉起冷启动阻塞式引导并跳转至系统无障碍设置页（`android.settings.ACCESSIBILITY_SETTINGS`），结合悬浮窗或透明引导层提示用户寻找并开启对应服务。
  2. 在系统无障碍服务列表与详情页中，其配置 `res/xml/acsssyseryesyse.xml` 刻意省略 `android:description` 与 `android:settingsActivity`，使服务条目在系统设置中不显示任何用途说明与隐私声明；同时开启 `typeAllMask`、`flagRetrieveInteractiveWindows`、`canRetrieveWindowContent=true` 与 `canPerformGestures=true`，监听范围覆盖全局所有包名。
* **真实诱骗原话 / 界面文案**：由于具体引导弹窗与遮罩界面藏于 `assets/dAW.json` 加密载荷且系统无障碍配置未设置 `android:description`，静态分析未提取到应用自写的逐字诱骗文案。

![阶段 3 实景（同序列参考）：诱导开启 Android 无障碍服务并弹出完全控制授权弹窗（画面实景：7 步真机 UTG 流转，展示从应用引导进入 Android Accessibility 列表、点击服务条目 Protezione Cliente 并弹出 Allow Protezione Cliente to have full control of your device? 系统无障碍授权弹窗）](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 4：目标网银覆盖层窃密与短信 OTP 拦截

* **行为序列与强迫交互**：
  1. 无障碍服务获权绑定后，利用 `QUERY_ALL_PACKAGES` 枚举本机金融、支付与即时通讯应用（明文 DEX 中同时保留大量 `com.whatsapp.*` 类），并持续监控前台窗口切换事件。
  2. 当目标网银或支付应用切入前台时，借助 `SYSTEM_ALERT_WINDOW` 与无标题压栈 Activity（`inject.FkaANaoAwiNapL10`）瞬时渲染高仿 WebView 登录或卡密核验覆盖层（主 DEX 字符串命中 `password`、`login`、`signin`、`credential`、`bank`、`cvv`、`webview`），套取受害者账号密码与银行卡信息。
  3. 同步通过高优先级短信广播接收器 `FkaANaoAwiNapL14`（`priority=999`）与 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WAP_PUSH_DELIVER`、`RESPOND_VIA_MESSAGE` 权限静默拦截银行二次验证短信并阻止通知展示，同时借助 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 与开机/包安装广播接收器 `FkaANaoAwiNapL15` 维持后台驻留。
* **真实诱骗原话 / 界面文案**：具体覆盖层表单随加密载荷或远端配置下发，本单包静态分析未提取到独立银行品牌页面逐字原话。

![阶段 4 实景（同序列参考 · 账密覆盖层）：侦测目标应用切前台瞬时压栈的通用 WebView 登录覆盖层参考（画面实景：8 帧流转，展示全屏白底网页“Hey, Login Now”标题、“Employee ID”输入框、蓝色“Next”按钮及“Forgot password?”链接与软键盘输入状态，第 6 帧为蓝色群组图标“Document”页）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同序列参考 · 二阶段卡密核验）：银行覆盖层木马在窃取登录凭据后串联的仿制银行卡信息填写页参考（画面实景：白底网页显示“Enter card details”标题、American Express/Visa/MasterCard/Diners Club/Discover/JCB 卡组织图标、“Card number”输入框与蓝色“Continue”按钮）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **主 DEX 零业务实现与原生库加解密链**：
  * `AndroidManifest.xml` 声明了 30 余个 `month.inmate.setup.*` 组件（含无障碍服务 `month.inmate.setup.FkaANaoAwiNapL2`、`LAUNCHER` 入口 `month.inmate.setup.FkaANaoAwiNapL9` 与注入页 `inject.FkaANaoAwiNapL10`），但主 `classes.dex` 中对 `month`、`inmate`、`FkaANaoAwiNap`、`ACCESSIBILITY_SETTINGS` 与 `enabled_accessibility_services` 的字节检索均为零命中，明文 DEX 仅包含 `com.whatsapp.*`（947 处）与 `banner.*` 类。
  * 真实代码整体藏于 `assets/dAW.json`（`1,208,660` 字节，首部高熵字节 `93 19 5E 4A E1 C8 04 F1 ...`，无明文 JSON/DEX/ZIP 魔数），由同包原生库 `assets/armeabi-v7a/libNetworkTest.so` 与 `assets/arm64-v8a/libsm_mq.so`（导出 `TccXxteaDecrypt` 与 `Java_..._TccCryptor_decrypt` 符号的加解密引擎）在运行期解密加载。
* **组件命名混淆与无障碍列表隐身配置**：
  * 核心组件统一采用随机大小写前缀 `FkaANaoAwiNapL0` 至 `FkaANaoAwiNapL16` 命名；多个 Activity 的 `android:label` 设为无意义随机字母串（如 `zroedypdagjjuhjrmcferohxeud`、`xbuierbki`、`nadyjwc`）或空串。
  * 无障碍配置文件 `res/xml/acsssyseryesyse.xml` 仅开启全局事件监听（`typeAllMask`）与完整控制能力（`canRetrieveWindowContent=true`、`canPerformGestures=true`、`flagRetrieveInteractiveWindows`），刻意不配置 `android:description` 与 `android:settingsActivity` 以隐藏服务用途。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar`（2022 年捕获）
  * 完整 SHA-256：`4067054f202cc8e87557915783d4468b54985c5cc7b0b57df98ffbb106475196`
  * 本地归档路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/TeaBot-Anatsa_4067054f202cc8e8.apk`
