# [sample] Android 2021-11 Sova 仿英国 NHS COVID-19 公共卫生应用（无障碍诱导 + 屏幕亮度归零 + VPN 劫持原语实样）

* **攻击类型**：高危权限诱导 · 仿冒国家公共卫生防疫应用诱骗侧载与 Android 无障碍/通知监听银行木马（含黑屏掩护与会话劫持）
* **活跃时间与地区**：2021-11-02 捕获 · 针对英国公共卫生服务体系用户群体（俄罗斯地下银行木马 `Sova` 家族）
* **涉事软件与样本**：
  * **伪装应用名**：`NHS COVID-19`（冒充英国国民医疗服务体系官方防疫应用）
  * **恶意家族**：`Sova`（`Sova-Banker`）
  * **原始样本文件名 / 大小**：`1981394e719bdfd9e29d57386d8ca05ceecc2ddd31f658255c068d6963df17c1`（APK） / `5,216,747` bytes
  * **包名与随机化特征**：`com.kghlbqvf.kcanlzw.ksy`（随机三段式混淆包名与权威政务品牌名 `NHS COVID-19` 严重错配，`targetSdk=28`、`minSdk=24`）
  * **签名证书**：泄露的 AOSP 测试密钥（`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US`，SHA-256：`A4 0D A8 0A 59 D1 70 CA A9 50 CF 15 C1 8C 45 4D 47 A3 9B 26 98 9D 8B 64 0E CD 74 5B A7 1B F5 DC`）
  * **高危权限与组件**：`AndroidManifest.xml` 实测声明 35 项权限（基础分析统计 21 项核心权限），启用 `AccessibilityService`（`BIND_ACCESSIBILITY_SERVICE`）与 `NotificationListenerService`，包含 `READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`；DEX 命中 `screen_brightness_zero`、`keyguard_pin_check`、`vpn_service_prepare`、`webview_js_interface`
  * **SHA-256**：`1981394e719bdfd9e29d57386d8ca05ceecc2ddd31f658255c068d6963df17c1`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Sova-Banker_1981394e719b_1981394e719bdfd9e29d57386d8ca05ceecc2ddd31f658255c068d6963df17c1.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Sova-Banker_1981394e719bdfd9.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：公共卫生防疫通知伪装引流

* **行为序列与强迫交互**：
  1. 攻击者冒充英国国民医疗服务体系（NHS）发布官方防疫通知或健康应用更新提示，借疫情公共卫生权威背书诱导受害者下载名为 `NHS COVID-19` 的安装包。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 冒充英国官方防疫通知诱骗用户下载并安装 `NHS COVID-19` 应用。

#### 阶段 2：诱导侧载并规避来源校验

* **行为序列与强迫交互**：
  1. 用户侧载安装包名为 `com.kghlbqvf.kcanlzw.ksy`、显示名称为 `NHS COVID-19`、由泄露 AOSP 测试钥签发的恶意 APK（5.21 MB）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：ARSC 明文诱导弹窗与无障碍/通知权限强迫授权

* **行为序列与强迫交互**：
  1. 应用启动后读取 ARSC 资源中的无障碍诱导键（`enable_accessibility_title`、`enable_accessibility_message`、`managing_service_message`），弹出单步显性借口阻断弹窗，强迫引导用户前往系统无障碍设置列表开启服务；若用户拒绝或返回，则剥离取消路径并反复重弹阻断框。
  2. 同步诱导并开启通知监听服务（`NotificationListenerService`）及悬浮窗权限（`SYSTEM_ALERT_WINDOW`）。
* **真实诱骗原话 / 界面文案**：

> **【包内 ARSC 资源键名留存】**
> * `enable_accessibility_title`、`enable_accessibility_message`、`managing_service_message`（用于向受害者展示无障碍权限开启强迫引导文案）

![阶段 3 实景（参考实景 · 同行为序列机制参照）：单步显性借口阻断弹窗诱导跳转无障碍列表、拒绝后循环重弹死循环的 9 步真机 UTG 流转参照（非本样本自身界面，画面为 Lucy 家族 Streaming Video Optimization 借视频播放重弹 Attention 弹窗流转）](../../../../assets/samples/android/0a5a317859cc_utg_storyboard.png)

#### 阶段 4：黑屏遮罩掩护、Cookie 窃取与金融覆写盗刷

* **行为序列与强迫交互**：
  1. 获权后，样本在后台调用 `screen_brightness_zero` 将设备屏幕亮度归零，掩盖后台自动化交互。
  2. 结合内嵌 8 份 HTML/JS 资产、`webview_js_interface`、`vpn_service_prepare` 与 `keyguard_pin_check`，窃取 Chrome 浏览器活跃 Cookie、200 余款银行与加密钱包应用凭据，以及联系人与短信动态验证码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳单 DEX 与包名错配特征**：
  * APK 含 1 个未加壳 DEX（`6,343,820` 字节，`packer_hits` 为空），无商用加壳保护。
  * 应用标签为公共卫生服务品牌 `NHS COVID-19`，但包名为随机三段字符 `com.kghlbqvf.kcanlzw.ksy`，且使用公开泄露的 AOSP 测试证书（`android@android.com`）签名。
* **清单权限与组件配置**：
  * `AndroidManifest.xml` 实测声明 35 项权限，启用 `AccessibilityService`（`BIND_ACCESSIBILITY_SERVICE`）、`NotificationListenerService`（`Accessibility=1`、`NotificationListener=1`、`Launchers=1`），并声明 `READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`。
* **ARSC 诱导键、DEX 原语与内嵌网页资产**：
  * ARSC 资源明文键名：`enable_accessibility_title`、`enable_accessibility_message`、`managing_service_message`。
  * DEX 高敏行为原语：`AccessibilityNodeInfo`、`screen_brightness_zero`、`keyguard_pin_check`、`vpn_service_prepare`、`webview_js_interface`。
  * 包内静态资源：包含 8 份内嵌 HTML/JS 资产用于 WebView 钓鱼或交互渲染。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原存档未关联外部网页报告 URL（本档案依据本地捕获实样静态逆向归档整理）。
* **真实下载样本**：
  * MalwareBazaar 来源池（`live_malwarebazaar`，情报标签：`android, apk, COVID-19, NHS, sova, zip`）｜SHA-256：`1981394e719bdfd9e29d57386d8ca05ceecc2ddd31f658255c068d6963df17c1`
  * 本地样本总库原始归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Sova-Banker_1981394e719b_1981394e719bdfd9e29d57386d8ca05ceecc2ddd31f658255c068d6963df17c1.zip`
  * 本地样本总库解包载荷：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Sova-Banker_1981394e719bdfd9.apk`
  * 本地语料库索引：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1981394e719bdfd9\1981394e719bdfd9e29d57386d8ca05ceecc2ddd31f658255c068d6963df17c1.apk`
