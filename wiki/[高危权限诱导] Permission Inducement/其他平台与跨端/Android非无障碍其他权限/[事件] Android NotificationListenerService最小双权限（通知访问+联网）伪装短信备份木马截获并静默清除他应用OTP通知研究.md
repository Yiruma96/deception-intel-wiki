# [事件] Android NotificationListenerService最小双权限（通知访问+联网）伪装短信备份木马截获并静默清除他应用OTP通知研究

* **攻击类型**：高危权限诱导 · 通知监听服务滥用（`NotificationListenerService`）与双权限伪装间谍木马（Trojan Spyware）
* **活跃时间与地区**：2016 年 5 月发布（发表于 *Procedia Computer Science* 83, ANT 2016，2016 年 12 月在线收录）· 全球范围实验验证（研究团队位于阿联酋 Khalifa University 与黎巴嫩 Lebanese American University，基于 Samsung Galaxy S4 测试 Android 4.3 KitKat 与 Android 5.0 Lollipop）· 文中引用行业背景：Spyware 与 Trojan 组合占全球网络犯罪 37%，Android 市场占比 45.4%（KitKat 占比 66.8%），Google Play 约 200 万款应用中申请 `READ_SMS` 权限者 61% 被判定为恶意、仅 12% 为良性，Kaspersky 拦截近 75 万次 Trojan-SMS 攻击，非官方商店下载量超 80 万次
* **涉事软件与样本**：伪装应用主题为「SMS backup」（短信备份与通知自定义回复工具） · 核心系统服务：`NotificationListenerService`（`onNotificationPosted()`、`cancelNotification()`）、`smsReceiver`（`onReceive()`） · 声明核心权限：`Notification Access`（通知使用权）与 `INTERNET`（联网权限），前端短信备份功能另依赖 `READ_SMS` 权限 · 攻击目标应用：WhatsApp、BBM、Facebook Messenger 及系统 SMS 短信

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与伪装分发

* **行为序列与强迫交互**：
  1. 攻击者将木马间谍软件（Spyware）隐藏在提供合法实用功能的特洛伊木马（Trojan）外壳中，开发为具备「短信备份（SMS backup）」及「带直接回复按钮的自定义短信通知（customized SMS notification with a reply option）」功能的 Android 应用。
  2. 为规避安全审查与用户对高敏权限的戒备，该恶意设计核心仅依赖两项常规/低戒心权限组合——「通知使用权（Notification Access）」与「网络权限（INTERNET）」，将真正的跨应用通知窃听隐藏在合法的短信备份表层功能之下。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 应用以提供合法的「短信消息备份（SMS messages backup）」及「带直接回复选项的自定义短信通知（customized SMS notification with a reply option）」作为功能掩护。

#### 阶段 2：诱导授予通知访问权限

* **行为序列与强迫交互**：
  1. 用户首次启动该「SMS backup」应用后，应用界面立即弹出提示框，告知用户需要前往系统设置开启「通知使用权（Notification Access）」才能使用应用功能。
  2. 用户点击弹窗上的 `"OK"` 按钮后，应用直接将界面跳转至 Android 系统「通知使用权（Notification Access）」设置页面，诱导用户手动勾选授权开关。
  3. 一旦用户开启「Notification Access」，后台的 `NotificationListener` 与 `smsReceiver` 两个服务随即获得系统回调资格并在后台启动运行。
* **真实诱骗原话 / 界面文案**：

> **【弹窗引导文案（原文转述与按钮原词）】**
> * 首次启动时弹出提示框，要求用户前往系统设置开启「Notification Access」权限以允许应用运行其核心功能，并附带 `"OK"` 按钮用于跳转至通知访问设置页。

#### 阶段 3：端内交互配置与接管通知展示

* **行为序列与强迫交互**：
  1. 授权完成后，用户返回应用主界面，在主屏幕的 `EditText` 输入框中填入用于接收备份短信的个人邮箱地址（该输入框仅校验邮箱格式并拒绝其他格式输入），以激活前端短信备份服务。
  2. 当设备收到新短信时，`smsReceiver` 的 `onReceive()` 方法提取短信内容并发送至用户登记的备份邮箱，同时生成带有 `"reply"` 按钮的自定义替换通知；点击 `"reply"` 后弹出含 `EditText` 与 `"send"` 按钮的回复对话框，允许用户在不退出当前运行应用的情况下直接回复短信。
  3. 与此同时，木马调用 `NotificationListener` 服务的 `cancelNotification()` 方法删除系统原始通知，从而实现对通知展示层的完全接管；论文指出，在恶意扩展场景下，此类权限同样支持在通知显示前对其内容进行篡改或直接静默删除。
* **真实诱骗原话 / 界面文案**：

> **【端内交互控件原文标签】**
> * 替换通知操作按钮：`"reply"`
> * 快捷回复弹窗提交按钮：`"send"`

#### 阶段 4：后台跨应用消息截获与外传

* **行为序列与强迫交互**：
  1. 当目标应用（WhatsApp、BBM、Facebook Messenger 等）弹出新通知时，系统触发后台 `NotificationListener` 服务的 `onNotificationPosted()` 回调。
  2. 木马从通知视图对象中解析 `bigContentView`（包含完整消息正文）与 `TickerText`（通常包含消息头部或摘要）字段以提取聊天与通知报文。
  3. 在 Android 4.3（KitKat）及更早版本中，`bigContentView` 与 `TickerText` 均可直接读取，木马成功截获 WhatsApp、BBM、Facebook Messenger 及 SMS 全部测试应用的消息内容；在 Android 5.0（Lollipop）中，系统限制跨应用读取 `bigContentView`（返回 `NULL`），从而阻断了 WhatsApp 与 Facebook Messenger 通知正文窃取，但因 BBM 仍将完整消息写入 `TickerText` 字段且 SMS 备份功能持有 `READ_SMS` 权限，BBM 与 SMS 消息在 Android 5.0 上仍可被持续截获。
  4. 提取到的第三方应用私密消息及通知内容经由 `INTERNET` 权限在用户完全不知情的情况下静默发送至攻击者指定的邮箱。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **核心权限与服务架构**：
  * 仅申请 `Notification Access`（通知使用权）与 `INTERNET`（网络访问）即可完成跨应用通知捕获、修改/删除与外传；前端短信备份功能同时借助 `READ_SMS`。
  * 核心组件包括 `NotificationListener`（继承 `NotificationListenerService`）与 `smsReceiver`。
* **关键 API 与字段提取逻辑**：
  * **通知截获**：在 `NotificationListener.onNotificationPosted()` 中读取目标通知的 `bigContentView` 与 `TickerText` 字段（WhatsApp、Facebook Messenger 依赖 `bigContentView`；BBM 在 Android 5.0 仍因将完整消息置于 `TickerText` 而暴露）。
  * **通知静默清除与替换**：在 `smsReceiver.onReceive()` 中构建仿制/自定义通知，同时调用 `NotificationListener.cancelNotification()` 删除原始通知，使恶意程序具备在通知呈现给用户前篡改或抹除通知（含敏感提示与验证码通知）的能力。
  * **数据回传**：通过 `INTERNET` 权限将截获的消息正文自动发送至攻击者预设邮箱。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [An Android-based Trojan Spyware to Study the NotificationListener Service Vulnerability - ResearchGate](https://www.researchgate.net/publication/303028540_An_Android-based_Trojan_Spyware_to_Study_the_NotificationListener_Service_Vulnerability)
