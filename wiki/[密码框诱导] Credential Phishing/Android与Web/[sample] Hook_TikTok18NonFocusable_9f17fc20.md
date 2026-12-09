# [sample] Hook 家族伪装成人短视频 `tiktok+18` 纯空白冷启动与点击穿透 WebView 遮罩样本（`9f17fc20c5c7`）

* **攻击类型**：密码框诱导 · Android 移动网银 WebView 覆盖层钓鱼与无障碍强迫授权（`Hook` 家族成人社工诱饵与不可聚焦悬浮遮罩变体）
* **活跃时间与地区**：2024 年首次捕获并完成真机 UTG 实测 · 面向全球移动端用户（以非金融类成人短视频诱饵切入后实施银行/金融覆盖层窃密）
* **涉事软件与样本**：
  * **恶意家族**：`Hook`（Android 平台）
  * **伪装名称 / 包名**：桌面显示名与无障碍服务名称均伪装为成人短视频诱饵 `tiktok+18`，真实包名为 `com.mugitepefaxade.ponowe`（主 `targetActivity` 为 `com.mugitepefaxade.ponowe.zopulalekutu`）
  * **多品牌伪装别名**：Manifest 内置十余个复用同一 `targetActivity` 的 `activity-alias`，涵盖 TikTok、Facebook、Google Play、Gmail、Contacts、WhatsApp、YouTube、Chrome、Instagram、Telegram 等图标与名称（默认 `enabled=false`，可运行时动态切换）
  * **高危权限（Manifest 声明 35 项权限）**：`BIND_ACCESSIBILITY_SERVICE`（`AccessibilityService`）、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 等
  * **样本 SHA-256**：`9f17fc20c5c725707168b93690063638cb6e5b3a7b77b3e826e8458a79eb36e2`（APK 体积 `2,934,067` 字节；本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hook_9f17fc20c5c7.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：成人短视频诱饵投放与纯空白冷启动直跳

* **行为序列与强迫交互**：
  1. 攻击者利用成人/擦边短视频关键词将恶意包包装为 `tiktok+18`，诱导用户通过非官方渠道侧载安装（证实非金融题材应用同样被广泛用作银行木马的初始引流入口）。
  2. 受害者首次点击图标冷启动应用后，程序既不展示任何短视频内容，也不提供功能说明或取消入口，而是直接以纯空白界面触发 `ACTION_ACCESSIBILITY_SETTINGS` 跳转，强行将用户送入系统无障碍设置页。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（该样本冷启动采用纯空白界面零说明直接跳转系统设置）。

#### 阶段 2：点击穿透（不可聚焦）WebView 浮层叠加与 2 秒重跳逼权

* **行为序列与强迫交互**：
  1. 跳转进入系统无障碍设置页后，木马在系统界面上方叠加一个**不可聚焦（non-focusable，支持点击穿透）**的 WebView 悬浮遮罩层用于渲染引导或遮挡提示（本样本在离线实测环境下该悬浮 WebView 区域呈空内容占位）。
  2. 木马在后台运行 2 秒定时轮询任务并结合 Activity `onResume` 回调持续检测无障碍服务状态：只要用户未开启名为 `tiktok+18` 的无障碍服务，系统就会被不断强制拉回无障碍设置页，直至用户被迫进入服务详情页并在系统全权控制警告框中点击允许。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（内置悬浮 WebView 引导在该样本本地离线状态下为空占位；系统层面的控制警告框由 Android 系统按固定格式弹出）。

![阶段 2 实景（同行为序列系统无障碍授权流程参照）：从应用引导跳转 Android Accessibility 列表、进入服务详情并弹出 `Allow ... to have full control of your device?` 系统全权控制授权确认框](../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 3：监控目标金融应用切前台并注入 WebView 登录覆盖层

* **行为序列与强迫交互**：
  1. 成功骗取无障碍权限后，木马依托 `QUERY_ALL_PACKAGES` 检索设备已安装的银行、支付及钱包应用，并通过无障碍事件实时监听前台窗口包名切换。
  2. 每当目标金融应用被打开切入前台时，木马在目标界面上方瞬时压栈由远端或本地 HTML 驱动的全屏 WebView 登录覆盖层，仿冒登录框窃取受害者的账户名与登录密码。
* **真实诱骗原话 / 界面文案**：

> **【同序列移动网银 WebView 覆盖层典型索密文案（参照实景）】**
> * `"Hey, Login Now"` / `"Next"` / `"Forgot password?"`（嘿，立即登录 / 下一步 / 忘记密码？）

![阶段 3 实景（同行为序列通用 WebView 登录覆盖层实拍参照）：目标应用切前台时瞬时压栈的 WebView 登录表单，诱导用户输入账号口令并提交](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

#### 阶段 4：二阶段银行卡密窃取、短信 OTP 劫持与社交/系统图标隐匿

* **行为序列与强迫交互**：
  1. 获取账密后，木马进一步弹出银行卡信息核验覆盖层，诱骗受害者提交卡号及安全校验信息以完成盗刷准备。
  2. 借助 `READ_SMS`、`RECEIVE_SMS` 与 `SEND_SMS` 权限截获并转发银行动态短信验证码（OTP），同时读取设备通讯录（`READ_CONTACTS`）。
  3. 依靠 `BIND_DEVICE_ADMIN` 阻止常规卸载，并随时激活 Manifest 中内置的 Facebook、WhatsApp、Gmail、Google Play、Chrome 等桌面别名完成伪装隐藏。
* **真实诱骗原话 / 界面文案**：

> **【同序列二阶段卡密核验覆盖层表单原话（参照实景）】**
> * `"Enter card details"` / `"Card number"` / `"Continue"`（输入银行卡详情 / 卡号 / 继续）

![阶段 4 实景（同行为序列二阶段卡密核验 WebView 覆盖层参照）：仿制多卡组织标识的卡号填写页面，诱导用户补全支付卡片凭据](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文结构与组件体积**：样本为未加壳标准 APK，含 1 个明文 `classes.dex`（体积 `6,789,920` 字节），无商用加壳特征；`AndroidManifest.xml` 明文声明 35 项权限。
* **不可聚焦点击穿透遮罩与双触发重拉循环**：
  * 悬浮在系统无障碍设置页上方的 WebView 窗口配置为不可聚焦（non-focusable），允许触摸事件直接穿透至底层系统设置开关，同时在视觉层叠加引导或遮挡提示。
  * 结合 `2s` 周期定时轮询与 Activity `onResume` 生命周期重跳，在无任何取消/跳过按钮的情况下持续阻断用户退出设置流。
* **同目标组件多品牌别名矩阵**：
  * `AndroidManifest.xml` 注册十余个 `activity-alias`，均指向同一目标 Activity `com.mugitepefaxade.ponowe.zopulalekutu`，默认 `enabled=false`，可动态替换为 Facebook、Google Play、Gmail、Contacts、WhatsApp、YouTube、Chrome、Instagram、Telegram 等合法应用外观。
* **核心高敏权限与组件清单**：
  * 明文包含 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地真机 UTG 实测与 APK 静态取证单包样本剖析（关联母事件档案：[Hook v3银行WebView钓鱼注入与黑屏凭据劫持木马](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[密码框诱导] Credential Phishing/[事件] Hook v3银行WebView钓鱼注入与黑屏凭据劫持木马.md)）
* **真实下载样本**：
  * **SHA-256**：`9f17fc20c5c725707168b93690063638cb6e5b3a7b77b3e826e8458a79eb36e2`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hook_9f17fc20c5c7.apk`（原始落盘路径：[Hook__9f17fc20c5.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hook__9f17fc20c5.apk)）
