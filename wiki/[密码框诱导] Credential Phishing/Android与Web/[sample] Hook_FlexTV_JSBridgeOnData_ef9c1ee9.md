# [sample] Hook 家族伪装 FlexTV 影视壳透明入口与 JS 桥接无障碍劫持样本（`ef9c1ee9c06e`）

* **攻击类型**：密码框诱导 · Android 移动网银 WebView 覆盖层钓鱼与无障碍凭据劫持（`Hook` 家族短剧/流媒体热点借壳变体）
* **活跃时间与地区**：2024 年首次捕获并完成真机 UTG 实测 · 面向全球移动金融与社交应用用户（样本包内含多语言/英文无障碍引导话术及跨国主流社交与 Google 系应用伪装别名）
* **涉事软件与样本**：
  * **恶意家族**：`Hook`（Android 平台）
  * **伪装名称 / 包名**：桌面应用名与系统无障碍服务名均伪装为热门短剧/影视应用 `FlexTV`，真实包名为 `com.gohaxacupumasa.kipo`
  * **多品牌变脸别名（Manifest 内置 `activity-alias`）**：内嵌 Facebook、Google Play、Gmail、Contacts、WhatsApp、YouTube、Chrome、Instagram 等十余个可运行时动态切换的图标与名称别名
  * **高危权限（Manifest 声明 35 项权限）**：`BIND_ACCESSIBILITY_SERVICE`（`AccessibilityService`）、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`（悬浮窗叠加）等
  * **样本 SHA-256**：`ef9c1ee9c06e8f6f92e9388e445d268072a321a4bf77704054dfdfbc68bd8830`（APK 体积 `2,934,135` 字节；本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hook_ef9c1ee9c06e8f6f.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借壳伪装分发与透明单空格冷启动阻断

* **行为序列与强迫交互**：
  1. 攻击者以热门短剧/流媒体应用名称 `FlexTV` 作为社工诱饵外壳，诱使受害者侧载安装真实包名为 `com.gohaxacupumasa.kipo` 的恶意 APK。
  2. 受害者点击桌面 `FlexTV` 图标冷启动应用后，恶意程序并不呈现任何影视播放或正常业务界面；其启动 Activity 仅包含一个单空格 `TextView` 的透明主题页面，实质上在零业务展示下直接加载内嵌本地 HTML 的 WebView 引导层。
  3. 应用持续向系统通知栏推送高仿引导通知，催促用户立即启用 `FlexTV` 服务，并切断常规跳过或取消入口。
* **真实诱骗原话 / 界面文案**：

> **【应用持续推送的诱导通知横幅原话】**
> * `"FlexTV"` / `"Enable FlexTV"`（FlexTV / 启用 FlexTV）

#### 阶段 2：JS 桥接强跳无障碍设置、悬浮条遮罩与 2 秒拒权死循环

* **行为序列与强迫交互**：
  1. 透明启动页加载的本地 HTML 页面通过 JavaScript 桥接接口 `Android.onData` 直接拉起系统「无障碍（Accessibility）」设置列表页，并在列表的「已下载的应用（Downloaded apps）」中展示带有渔钩（Hook）图标的 `FlexTV` 条目（初始状态为 `Off`）。
  2. 当系统处于无障碍设置页时，木马在设置页面上方叠加半透明悬浮 WebView 引导条，干扰用户正常判断，并以每 2 秒一次的定时轮询机制反复重跳回无障碍设置页，形成无退路的强迫循环。
  3. 受害者点击进入 `FlexTV` 无障碍服务详情页后，恶意软件在系统原生的服务说明栏（`android:description`）中注入欺骗性操作提示，彻底隐瞒其读屏、按键记录与窗口覆盖能力，反而以“若权限已开启请先关闭再重新打开”的话术降低用户对系统高危警告弹窗的戒备。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务详情页恶意植入说明（`android:description` 原文）】**
> * `"If accessibility permission has been on, please turn off then turn on."`（如果无障碍权限已开启，请先关闭然后再打开。）
>
> **【原文转述话术】**
> * 引导界面以刷新状态为由诱导用户反复开关 `FlexTV` 无障碍开关，隐瞒读取屏幕内容、监听按键输入及控制设备手势等真实能力。

![阶段 2 实景（本样本真机 UTG 实采高清单帧）：Android 系统 Accessibility 已下载应用列表中呈现的伪装条目 `FlexTV`（Off），图标为 Hook 家族特征渔钩图案](../../assets/samples/android/ef9c1ee9c06e_raw_frame.png)

![阶段 2 实景（本样本真机 UTG 多步流转实拍）：完整记录通知栏 `FlexTV / Enable FlexTV` 持续催促、跳转系统无障碍列表、进入服务详情页展示 `If accessibility permission has been on, please turn off then turn on.` 诱导说明以及触发系统警告弹窗的全过程](../../assets/samples/android/ef9c1ee9c06e_utg_storyboard.png)

#### 阶段 3：目标银行应用切前台侦测与 WebView 凭据覆盖层劫持

* **行为序列与强迫交互**：
  1. 一旦受害者在系统警告弹窗中点击允许，木马即获得全量无障碍服务权限（读屏、界面注入、模拟手势）并结合 `QUERY_ALL_PACKAGES` 监控设备已安装及前台切换的应用包名，同时借助 `BIND_DEVICE_ADMIN` 激活设备管理器以对抗后续卸载。
  2. 当无障碍服务侦测到目标银行、支付或加密货币应用被用户打开并切入前台时，木马瞬时在合法应用窗口上方压栈全屏 WebView 动态 HTML 钓鱼覆盖层，渲染高仿登录表单窃取受害者的账号、登录密码及员工/客户口令。
  3. 覆盖层通过 WebView DOM 与系统弹窗抢占交互焦点，截留全部输入凭据并回传远端控制端。
* **真实诱骗原话 / 界面文案**：

> **【同序列移动网银 WebView 覆盖层典型索密文案（参照实景）】**
> * `"Hey, Login Now"` / `"Next"` / `"Forgot password?"`（嘿，立即登录 / 下一步 / 忘记密码？）

![阶段 3 实景（同行为序列通用 WebView 登录覆盖层实拍参照）：侦测目标应用切前台后瞬时压栈全屏 WebView 登录框，诱导用户输入账号与密码并点击蓝色提交按钮](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

#### 阶段 4：二阶段银行卡密收割、短信拦截与多品牌图标变脸隐藏

* **行为序列与强迫交互**：
  1. 在窃取基础登录口令后，恶意程序进一步下发或串联二阶段银行卡信息核验覆盖层页面，诱骗用户补充填写完整的银行卡号、有效期、CVV 安全码等敏感支付凭据，完成资金盗刷拼图。
  2. 依托清单声明的 `READ_SMS`、`RECEIVE_SMS` 与 `SEND_SMS` 权限，木马在后台静默拦截银行一次性验证码（OTP）并阻断或转发短信通知，同时读取通讯录（`READ_CONTACTS`）用于后续扩散或社工核验。
  3. 在获得持久权限后，木马可动态启用 Manifest 中预设的 `activity-alias`（如 Facebook、WhatsApp、Google Play、Gmail、Chrome、Instagram 等），将自身桌面图标与名称替换为常见系统或社交应用以逃避受害者排查与卸载。
* **真实诱骗原话 / 界面文案**：

> **【同序列二阶段卡密核验覆盖层表单原话（参照实景）】**
> * `"Enter card details"` / `"Card number"` / `"Continue"`（输入银行卡详情 / 卡号 / 继续）

![阶段 4 实景（同行为序列二阶段卡密核验 WebView 覆盖层参照）：仿制主流卡组织标识与表单页，诱导用户补全银行卡号及安全核验信息](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文结构与组件体积**：样本为未加壳标准 APK，内置 1 个明文 `classes.dex`（体积 `6,778,380` 字节），无商用加壳特征；`AndroidManifest.xml` 明文声明 35 项权限。
* **透明单空格启动页与 JS 桥接机制**：
  * 启动 Activity 采用透明主题，界面仅渲染单空格 `TextView`，运行后直接托管内置 HTML/WebView 引导层。
  * 通过暴露给 WebView 的 JavaScript 桥接方法 `Android.onData`，从网页逻辑直接向系统触发无障碍设置跳转（`ACTION_ACCESSIBILITY_SETTINGS`）与悬浮引导条叠加。
* **多品牌动态变脸伪装（`activity-alias`）**：
  * `AndroidManifest.xml` 内置 Facebook、Google Play、Gmail、Contacts、WhatsApp、YouTube、Chrome、Instagram 等十余个 `activity-alias` 组件，在未激活前保持默认关闭或切换配置，支持运行期动态替换桌面图标与显示名。
* **高危权限与反卸载配置**：
  * 明文包含 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`，将无障碍劫持、设备管理器防卸载、全包名探测与短信 OTP 拦截融为一体。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地真机 UTG 实测与 APK 静态取证单包样本剖析（关联母事件档案：[Hook v3银行WebView钓鱼注入与黑屏凭据劫持木马](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[密码框诱导] Credential Phishing/[事件] Hook v3银行WebView钓鱼注入与黑屏凭据劫持木马.md)）
* **真实下载样本**：
  * **SHA-256**：`ef9c1ee9c06e8f6f92e9388e445d268072a321a4bf77704054dfdfbc68bd8830`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hook_ef9c1ee9c06e8f6f.apk`（原始落盘路径：[Hook__ef9c1ee9c0.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hook__ef9c1ee9c0.apk)）
