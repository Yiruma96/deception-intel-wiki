# [sample] Hook 家族伪装 Googlecom 与系统通讯录 Contacts 的 `type=2006` 悬浮层及 `PendingIntent` 自启劫持样本（`c5c5a99fb79e`）

* **攻击类型**：密码框诱导 · Android 移动网银 WebView 覆盖层钓鱼与系统级悬浮窗/无障碍强迫授权（`Hook` 家族系统通讯录与大厂多别名伪装变体）
* **活跃时间与地区**：2024 年首次捕获并完成真机 UTG 实测 · 面向全球 Android 移动金融与通信用户
* **涉事软件与样本**：
  * **恶意家族**：`Hook`（Android 平台）
  * **伪装名称 / 包名**：桌面显示名为 `Googlecom`，系统无障碍服务名称冒充系统应用 `Contacts`，真实包名为 `com.sonirupiwebidoti.geyosego`
  * **大厂多品牌动态别名（11 个 `activity-alias`）**：共用同一 `targetActivity`，涵盖 Facebook、Google Play、Gmail、Contacts、WhatsApp、YouTube、Chrome、Instagram、TikTok、Telegram 等图标与名称（默认 `enabled=false`，运行期通过 `setComponentEnabledSetting` 动态启停）
  * **高危权限（Manifest 声明 35 项权限）**：`BIND_ACCESSIBILITY_SERVICE`（`AccessibilityService` / `AccessibilityNodeInfo`）、`BIND_DEVICE_ADMIN`、`MediaProjection`（屏幕录制）、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`SYSTEM_ALERT_WINDOW`（`type=2006` 系统悬浮窗）等
  * **样本 SHA-256**：`c5c5a99fb79efb383586ed7f7e16419dbb2b02a829aa0f976eadce9581edba44`（APK 体积 `1,143,084` 字节；本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hook_c5c5a99fb79efb38.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：大厂外壳投放与 `type=2006` 系统悬浮窗空白冷启动

* **行为序列与强迫交互**：
  1. 恶意 APK 以冒充谷歌生态的 `Googlecom` 作为初始桌面名称进行投放，诱导用户安装。
  2. 冷启动进入空白主界面后，木马在后台静默检测无障碍服务是否已开启；一旦判定未授权，立即启用 `type=2006` 系统级悬浮窗载体加载远端 Base64 编码的 HTML 引导页面。
  3. 与此同时，木马向通知栏持续发送名为 `Googlecom` 的常驻通知横幅，重复催促用户启用所谓的 `Contacts` 服务。
* **真实诱骗原话 / 界面文案**：

> **【通知栏持续催促横幅原话】**
> * `"Googlecom"` / `"Enable Contacts"`（Googlecom / 启用通讯录）

#### 阶段 2：冒充 `Contacts` 无障碍服务、`PendingIntent` 自启死循环与底栏遮罩

* **行为序列与强迫交互**：
  1. 应用强制跳转至 Android 系统「无障碍（Accessibility）」设置列表，列表中的「已下载的应用」赫然显示名为 `Contacts`（Off）的条目，借用系统通讯录名称降低用户警惕（图标仍带有 Hook 家族渔钩标记）。
  2. 木马在无障碍设置页上方叠加底部 WebView 遮罩，并配合 `2000ms` / `3000ms` 定时器与 `PendingIntent` 自重启机制不断拉起授权流程——即便受害者尝试手动划掉最近任务卡片或点击拒绝退出到桌面，后台任务与通知横幅仍持续驻留并伺机重新唤起。
  3. 当用户进入 `Contacts` 无障碍服务详情页时，说明区域展示“如果无障碍权限已开启，请先关闭再打开”的刷新式诱导语，诱导用户忽略系统高危控制提示并完成授权。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务详情页恶意植入说明（`android:description` 原文）】**
> * `"If accessibility permission has been on, please turn off then turn on."`（如果无障碍权限已开启，请先关闭然后再打开。）
>
> **【原文转述话术】**
> * 引导页面与服务说明以“刷新通讯录/服务状态”为借口，要求用户反复开关标记为 `Contacts` 的无障碍权限项，全程隐瞒其全屏读屏与录屏能力。

![阶段 2 实景（本样本真机 UTG 实采高清单帧）：Android 系统 Accessibility 页面将恶意服务名称伪装为系统应用 `Contacts`（Off）](../../assets/samples/android/c5c5a99fb79e_raw_frame.png)

![阶段 2 实景（本样本真机 UTG 多步流转实拍）：展示 `Googlecom / Enable Contacts` 通知横幅持续驻留、跳转无障碍列表、进入 `Contacts` 服务详情页显示 `If accessibility permission has been on, please turn off then turn on.` 文案及拒权后桌面通知持续留存的过程](../../assets/samples/android/c5c5a99fb79e_utg_storyboard.png)

#### 阶段 3：目标网银切前台捕捉与 WebView 账号密码覆盖层注入

* **行为序列与强迫交互**：
  1. 获取无障碍权限后，木马同时结合 `PACKAGE_USAGE_STATS` 与 `QUERY_ALL_PACKAGES` 实时监控设备应用使用状态，并借助 `AccessibilityNodeInfo` 解析当前屏幕控件树。
  2. 当目标网银、支付或企业认证应用切入前台瞬间，木马立即在原应用上方压栈全屏 WebView 动态 HTML 钓鱼页，诱导受害者重新输入账号、密码或登录口令。
  3. 在部分场景中，木马还可调起 `MediaProjection` 屏幕捕获能力对敏感操作界面进行后台截屏或录屏窃取。
* **真实诱骗原话 / 界面文案**：

> **【同序列移动网银 WebView 覆盖层典型索密文案（参照实景）】**
> * `"Hey, Login Now"` / `"Next"` / `"Forgot password?"`（嘿，立即登录 / 下一步 / 忘记密码？）

![阶段 3 实景（同行为序列通用 WebView 登录覆盖层实拍参照）：目标应用切前台瞬时压栈的 WebView 登录表单，诱导用户输入账号密码并提交](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

#### 阶段 4：二阶段银行卡密套取、设备管理器锁死与 11 品牌动态换脸隐藏

* **行为序列与强迫交互**：
  1. 在首次套取登录口令后，覆盖层可继续推进至二阶段银行卡绑定与卡密核验页，采集受害者卡号与安全校验信息。
  2. 木马利用 `BIND_DEVICE_ADMIN` 权限阻断用户从系统设置常规卸载应用，并通过读取通讯录（`READ_CONTACTS`）收集受害者社交关系数据。
  3. 攻击者通过调用 `setComponentEnabledSetting` 动态启用 Manifest 中预埋的 10 余个知名应用 `activity-alias`（如 WhatsApp、Gmail、YouTube、TikTok、Telegram 等），将桌面图标伪装成系统或高频社交应用，实现长期潜伏。
* **真实诱骗原话 / 界面文案**：

> **【同序列二阶段卡密核验覆盖层表单原话（参照实景）】**
> * `"Enter card details"` / `"Card number"` / `"Continue"`（输入银行卡详情 / 卡号 / 继续）

![阶段 4 实景（同行为序列二阶段卡密核验 WebView 覆盖层参照）：仿冒卡组织与银行卡信息填写表单，诱骗受害者录入银行卡号等支付凭据](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文结构与 DEX 规模**：样本为未加壳标准 APK，含 1 个明文 `classes.dex`（体积 `1,524,096` 字节），`AndroidManifest.xml` 明文声明 35 项权限。
* **11 个 `activity-alias` 动态组件伪装**：
  * Manifest 注册 11 个共用同一 `targetActivity` 的 `activity-alias`，涵盖 `Googlecom`、`Facebook`、`Google Play`、`Gmail`、`Contacts`、`WhatsApp`、`YouTube`、`Chrome`、`Instagram`、`TikTok`、`Telegram`。
  * 别名组件默认配置 `enabled=false`，运行期由木马按需调用 `PackageManager.setComponentEnabledSetting` 切换桌面入口身份。
* **`type=2006` 悬浮窗与 `PendingIntent` 保活拉起**：
  * 诱导页运行于 `type=2006` 系统悬浮窗上下文中，加载远端下发的 Base64 编码 HTML 内容，避免占用常规任务栈可见性。
  * 结合 `2000ms` / `3000ms` 定时调度与 `PendingIntent` 触发机制，在用户尝试关闭或划除任务卡片后实现自重启回拉。
* **全量监控与录屏权限组合**：
  * DEX 与 Manifest 明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地真机 UTG 实测与 APK 静态取证单包样本剖析（关联母事件档案：[Hook v3银行WebView钓鱼注入与黑屏凭据劫持木马](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[密码框诱导] Credential Phishing/[事件] Hook v3银行WebView钓鱼注入与黑屏凭据劫持木马.md)）
* **真实下载样本**：
  * **SHA-256**：`c5c5a99fb79efb383586ed7f7e16419dbb2b02a829aa0f976eadce9581edba44`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hook_c5c5a99fb79efb38.apk`（原始落盘路径：[Hook__c5c5a99fb7.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hook__c5c5a99fb7.apk)）
