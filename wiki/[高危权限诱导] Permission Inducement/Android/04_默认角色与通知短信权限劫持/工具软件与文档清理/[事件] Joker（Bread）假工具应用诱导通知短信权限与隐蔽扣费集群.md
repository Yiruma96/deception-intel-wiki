# [事件] Joker（Bread）假工具应用诱导通知短信权限与隐蔽扣费集群

* **攻击类型**：金融欺诈 · 恶意订阅木马（Bread / Joker）隐蔽权限诱导、后台 WebView 自动点击与运营商话费暗扣
* **活跃时间与地区**：2020 年 1 月由 Google Android 安全团队公开披露（长期活跃潜伏） · 全球范围（依托 Google Play 官方应用市场分发波及多国用户）
* **涉事软件与样本**：
  * **恶意家族**：`Bread`（业界通称 `Joker`）
  * **涉事载体与接口特征**：伪装为正常工具类 Android 应用上架 Google Play；结合 JNI 原生层 `Java_com_mbv_a_sdklibrary_manager_JniManager_nativesend` 调用 `android/telephony/SmsManager` 发送付费短信，并利用通知读取权限（Notification Listener）及短信读取权限（SMS Read）配合后台不可见 WebView 完成扣费
  * **报告示意图披露的典型付费指令示例**：向短号 `8888` 发送内容 `GAMES`（对应移动账单扣费项目 `Game Subscription $5.00`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（洁净上架积累口碑并通过更新投毒）

* **行为序列与强迫交互**：
  1. 攻击者先将完全洁净、无恶意代码的工具类外壳应用提交上架至 Google Play 官方应用商店。
  2. 待应用通过商店初始审核并积累一定安装量与用户信任口碑后，攻击者再通过后续应用版本更新将恶意扣费模块动态下发至用户设备，规避首次上架审查。
* **真实诱骗原话 / 界面文案**：原文未披露商店上架或更新说明的具体文案，其核心引流手段为合法工具外壳伪装与版本分阶段投毒。

#### 阶段 2：端内正常工具界面诱导授予通知监听或短信权限

* **行为序列与强迫交互**：
  1. 受害者打开已更新投毒的工具类应用后，应用借助看似正常的日常工具功能界面弹出权限申请，诱导受害者授予**通知监听/读取权限**或**短信读取权限**。
  2. 一旦受害者授权，恶意应用即获得读取所有系统通知栏推送或收件箱短信内容的能力，为后续静默截获运营商确认验证码铺平道路。
* **真实诱骗原话 / 界面文案**：原文未披露具体弹窗诱骗文字；涉事应用借助看似合法的日常工具交互界面掩护，诱导用户同意通知监听或短信权限授权。

#### 阶段 3：后台不可见 WebView 打开计费页并自动模拟点击确认

* **行为序列与强迫交互**：
  1. 恶意模块在后台静默开启隐藏的 `WebView` 加载运营商付费订阅或内容计费网页。
  2. 攻击代码在隐藏页面中自动执行模拟点击操作触发订购确认——Google 安全团队明确指出，即便受害者本人从未点击“确认（Confirm）”按钮，计费流程也已在后台悄然启动（原文："The billing process commences even if you don't hit the “Confirm” button."）。
* **真实诱骗原话 / 界面文案**：本阶段在后台不可见 WebView 静默模拟交互，前端未向用户展示真实扣费页面或诱导点击按钮。

#### 阶段 4：拦截验证码完成隐蔽扣费与虚假退订掩护

* **行为序列与强迫交互**：
  1. 当运营商要求输入短信验证码以核验订阅时，Joker（Bread）利用此前获取的短信读取或通知监听权限在后台自动截获确认码并回填完成订购；在部分变体中亦直接通过原生代码静默向高价短号（如官方流程示意图所示的向 `8888` 发送 `GAMES` 指令）触发移动话费账单扣费（如 `Game Subscription $5.00`）。
  2. 为防止受害者察觉并取消扣费，恶意流程还会提供虚假的退订号码，致使受害者在不知情的情况下持续承受运营商增值话费暗扣。
* **真实诱骗原话 / 界面文案**：本阶段以后台拦截短信/通知验证码及静默发起扣费为主；官方示意图中呈现的短信订购指令与账单条目为 `To 8888` 发送 `"GAMES"`、账单扣费项 `"Game Subscription $5.00"`，并向受害者提供虚假退订号码（具体虚假号码文本未在原文列明）。

![阶段 4 实景（报告原图）：Google 官方报告揭示短信短号订购（8888 / GAMES）触发移动账单订阅扣费（$5.00）流程](../../../../assets/report_screenshots/p3_ff/security-googleblog-com-62f4077443_f908b5fe.png)

---

### 真实样本静态逆向与代码对抗特征

* **Native 层（JNI / ARM 汇编）隐蔽短信发送机制**：
  * Google 官方报告逆向截图显示，样本将关键短信发送逻辑下沉至 Native C/C++ 动态库中逃避 Java/DEX 层静态扫描。导出函数 `Java_com_mbv_a_sdklibrary_manager_JniManager_nativesend` 在 ARM 汇编层面通过 JNI 函数 `FindClass`、`GetStaticMethodID`、`CallStaticObjectMethod`、`GetMethodID` 与 `CallVoidMethod` 动态反射调用 Java 类 `android/telephony/SmsManager`：
    1. 查找类 `"android/telephony/SmsManager"`；
    2. 获取并调用静态方法 `"getDefault"`（签名 `"()Landroid/telephony/SmsManager;"`）；
    3. 获取并调用实例方法 `"sendTextMessage"`（签名 `"(Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;..."`），在后台静默向运营商短号发送订购短信。

![静态逆向实景（报告原图）：IDA 反汇编展示 JniManager.nativesend 通过 JNI 反射调用 SmsManager.sendTextMessage](../../../../assets/report_screenshots/p3_ff/security-googleblog-com-62f4077443_b95f25f6.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [PHA Family Highlights: Bread (and Friends) - Google Online Security Blog](https://security.googleblog.com/2020/01/pha-family-highlights-bread-and-friends.html)
