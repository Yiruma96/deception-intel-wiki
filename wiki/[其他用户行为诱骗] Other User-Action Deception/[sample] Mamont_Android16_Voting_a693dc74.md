# [sample] Mamont_Android16_Voting_a693dc74（Mamont 2025-11 Android 16 投票钓鱼样本：零无障碍组合 A4 通知监听与默认短信劫持五大俄语银行）

* **攻击类型**：Android 金融短信/OTP 窃密木马（`Mamont`） · 熟人账号被盗扩散「投票」APK 侧载 + 零无障碍权限组合通知使用权与默认短信角色劫持银行验证码盗转资金
* **活跃时间与地区**：2025-11-13 21:25:03（首次捕获） · 面向俄语区用户及五大俄罗斯主流银行客户 · 原归档记录未披露具体受害人数、发案量与涉案金额
* **涉事软件与样本**：
  * **伪装应用与投递文件**：`Голосование`（俄语意为「投票」；投递安装包名 `Голосование.apk`，体积 `1,168,550` 字节）
  * **包名与 SDK 级别**：`chimera.steal.thorfinn`（`minSdk=26` / `targetSdk=36`，直接适配 Android 16）
  * **签名证书**：NP Manager 默认公开证书（`CN=np, OU=np, O=np, L=南京, ST=江苏, C=中国`，SHA-256：`49:26:82:F8:77:60:7E:E9...`，有效期 `2021–3020`）
  * **恶意家族**：`Mamont`
  * **硬编码目标银行客户端**：`com.idamob.tinkoff.android`（Tinkoff）、`com.yandex.bank`（Yandex Bank）、`ru.alfabank.mobile.android`（Alfa-Bank）、`ru.mts.bank`（MTS Bank）、`ru.vtb24.mobilebanking.android`（VTB Bank）
  * **特权服务与权限特征（32 项）**：`AccessibilityService=0`、`DeviceAdmin=0`、无悬浮窗覆盖权限；唯一特权组件为 `NotificationListenerService`（`label="Голосование"`）；权限含 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`RECEIVE_MMS`、`READ_CONTACTS`、`READ_PHONE_NUMBERS`、`CALL_PHONE`、`QUERY_ALL_PACKAGES`、`NFC`、`UWB_RANGING`、`RANGING`、`USB_PERMISSION`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
  * **SHA-256**：`a693dc74b646da11d2124f196c8e7da3758a6b5e932fa7e8fb7a42c1bc3d81a1`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Mamont_a693dc74b646_a693dc74b646da11d2124f196c8e7da3758a6b5e932fa7e8fb7a42c1bc3d81a1.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Mamont_a693dc74b646da11.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：熟人账号群发「投票」APK 社工引流与侧载安装

* **行为序列与强迫交互**：
  1. 攻击者利用已被攻陷的 Telegram 或 WhatsApp 联系人账号，向受害者通讯录好友群发投票拉票消息，并附带名为 `Голосование.apk`（俄语「投票」）的恶意安装包。
  2. 熟人社交关系背书显著降低了受害者对侧载 APK 文件的防备心理，促使其下载并完成本地安装。
* **真实诱骗原话 / 界面文案**：

> **【应用名称与投递文件名】**
> * `"Голосование"`（俄语：「投票」，投递文件名 `Голосование.apk`）
>
> **【原文转述话术】**
> * 攻击者借被盗的 Telegram/WhatsApp 联系人发送类似「帮我女儿/朋友投一票」的拉票信息并附带恶意 APK 安装包。

#### 阶段 2：规避系统受限设置拦截，诱导授予通知使用权与默认短信角色

* **行为序列与强迫交互**：
  1. 为绕过 Android 13–16 对侧载应用开启无障碍服务的「受限设置」高门槛拦截，本 `targetSdk=36` 样本在架构上彻底放弃申请 `AccessibilityService` 与 `DeviceAdmin`。
  2. 应用启动后，改由 `notif_listener_jump` 引导受害者开启通知使用权（`NotificationListenerService`，标签 `"Голосование"`），或触发 `default_sms_change` 诱导受害者将其设置为系统默认短信应用，借口为「接收投票核验码」。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 以「接收投票核验码」为由，诱导用户开启应用通知读取权限或将其设为系统默认短信应用。

#### 阶段 3：探测五大俄语银行并拦截 OTP 验证码完成盗刷与蠕虫裂变

* **行为序列与强迫交互**：
  1. 样本调用 `QUERY_ALL_PACKAGES` 探测手机内已安装的 Tinkoff、Yandex Bank、Alfa-Bank、MTS Bank、VTB Bank 客户端，同时利用 `READ_PHONE_NUMBERS` 读取本机手机号码。
  2. 攻击者触发银行快捷短信转账指令（如 `900` 或银行短信指令）或登录撞库，同步借助已窃取的通知监听权限与默认短信接收器静默截获银行动态 OTP 验证码与推送提醒并删除通知，完成无接触账户盗转。
  3. 窃密完成后，样本读取设备通讯录（`READ_CONTACTS`）并继续向亲友群发同一 `Голосование.apk`，形成自动化蠕虫扩散链条。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **零无障碍权限与多通道 OTP 劫持架构**：
  * 全包声明 `32` 项权限，但 `AccessibilityService = 0`、`DeviceAdmin = 0`、无悬浮窗覆盖权限，仅保留 `NotificationListenerService`（标签 `"Голосование"`）与全量短信收发权限（`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`RECEIVE_MMS`），专门规避仅聚焦无障碍权限的传统防御机制。
* **硬编码目标银行与行为锚点**：
  * 原归档逆向记录指出 DEX 逻辑包含 `notif_listener_jump` 与 `default_sms_change` 引导跳转行为，并硬编码锁定 5 家俄语银行包名：`com.idamob.tinkoff.android`、`com.yandex.bank`、`ru.alfabank.mobile.android`、`ru.mts.bank`、`ru.vtb24.mobilebanking.android`。
* **包名、证书与容器抗解析特征**：
  * 包名 `chimera.steal.thorfinn` 直接暴露 `steal` 窃密框架命名痕迹，却由南京 NP Manager 默认公开证书（`CN=np, OU=np, O=np, L=南京, ST=江苏, C=中国`，有效期 `2021–3020`）签发，形成明显的地区与工具错配特征。
  * 本地落盘实样体积为 `1,168,550` 字节，含 `137` 个 ZIP 条目、`1` 个 `classes.dex` 与 `4` 个 `androidx.graphics.path` 原生库，未包含 HTML 或网页登录覆盖层资产；ZIP 条目采用了非标准压缩方式，导致常规自动解析工具报 `That compression method is not supported` 错误而难以直接静态解包。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇由原样本归档记录及本地实样分析整理）。
* **真实下载样本**：
  * **来源池**：MalwareBazaar（首次捕获时间 `2025-11-13 21:25:03`，原始文件名 `Голосование.apk`）
  * **SHA-256**：`a693dc74b646da11d2124f196c8e7da3758a6b5e932fa7e8fb7a42c1bc3d81a1`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Mamont_a693dc74b646_a693dc74b646da11d2124f196c8e7da3758a6b5e932fa7e8fb7a42c1bc3d81a1.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Mamont_a693dc74b646da11.apk`
  * **本地历史归档样本路径**：[a693dc74b646da11d2124f196c8e7da3758a6b5e932fa7e8fb7a42c1bc3d81a1.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a693dc74b646da11/a693dc74b646da11d2124f196c8e7da3758a6b5e932fa7e8fb7a42c1bc3d81a1.apk)（加密归档包：[a693dc74b646da11d2124f196c8e7da3758a6b5e932fa7e8fb7a42c1bc3d81a1.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/a693dc74b646da11/a693dc74b646da11d2124f196c8e7da3758a6b5e932fa7e8fb7a42c1bc3d81a1.zip)，密码 `infected`）
