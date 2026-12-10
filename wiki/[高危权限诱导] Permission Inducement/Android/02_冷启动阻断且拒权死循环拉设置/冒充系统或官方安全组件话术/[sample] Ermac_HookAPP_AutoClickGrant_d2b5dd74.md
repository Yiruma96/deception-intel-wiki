# [sample] Ermac 银行木马远端 Base64 HTML 压栈、3 秒循环与授权瞬间自点开关样本（com.zejapizehiyuki.yijoro / d2b5dd74）

* **攻击类型**：高危权限诱导 · Android 银行木马借远端 Base64 HTML 遮罩、3 秒循环重拉、isAccessibilityTool 伪造与无障碍自点击完成批量授权
* **活跃时间与地区**：2024 年捕获（MalwareBazaar 2022–2026 样本池）· 具体涉案地区、感染量与损失金额原文未披露
* **涉事软件与样本**：恶意家族 `Ermac`；Android 包名 `com.zejapizehiyuki.yijoro`、桌面默认显示名 `HookAPP`、系统无障碍服务名 `HookAPPService`；宣称伪装品牌 `Chrome Update Service`，桌面图标可按设备已安装应用动态变脸伪装成 `10` 款主流应用（Telegram、Facebook、TikTok、Instagram、Chrome、YouTube、Google Play、Gmail、WhatsApp、Contacts）；高危权限与组件包括 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS` 等共 35 项权限；SHA-256 `d2b5dd74b5950953028cabf5d62c40366b14a2e803fb091500c6b6826f03f95e`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Ermac_d2b5dd74b5950953.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：十款主流应用动态变脸与冷启动无界面直跳设置

* **行为序列与强迫交互**：
  1. 样本安装后默认名称为 `HookAPP`，并可根据受害者手机上已安装的应用列表动态伪装图标为 Telegram、Facebook、TikTok、Instagram、Chrome、YouTube、Google Play、Gmail、WhatsApp 或 Contacts 等 10 款常用应用之一，同时常驻通知栏显示「启用 Chrome 更新服务」。
  2. 冷启动时不展示常规主界面，而是直接拉起系统无障碍设置页面（`ACTION_ACCESSIBILITY_SETTINGS`），并在设置页上方叠加远端下发的 Base64 编码 HTML 引导遮罩。
* **真实诱骗原话 / 界面文案**：

> **【常驻通知与伪装更新引导文案】**
> * `"HookAPP"` / `"Enable Chrome Update Service"`（HookAPP / 启用 Chrome 更新服务）

![阶段 1 实景（本机真机实拍）：深色模式下系统无障碍设置页顶部常驻「HookAPP / Enable Chrome Update Service」通知横幅，列表内显示 HookAPPService 开关条目](../../../../assets/samples/android/d2b5dd74b595_raw_frame.png)

#### 阶段 2：3 秒拒权死循环重拉与误导性描述诱开开关

* **行为序列与强迫交互**：
  1. 当用户退出设置页或拒绝开启无障碍权限时，样本通过每 3 秒一次的重跳机制强制重新拉起系统无障碍设置界面，形成拒权死循环。
  2. 在 `HookAPPService` 详情页中，`android:description` 字段同样不说明任何真实无障碍功能，而是诱导用户「若权限已开启请关闭再重新打开」，促使目标反复操作开关。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务详情页误导性描述原文】**
> * `"If accessibility permission has been on, please turn off then turn on."`（如果无障碍权限已经开启，请先关闭然后再打开。）

![阶段 2 实景（本机真机实拍 UTG 全流转图）：记录深色模式无障碍列表、HookAPPService 详情页描述文案及返回桌面后通知持续驻留状态](../../../../assets/samples/android/d2b5dd74b595_utg_storyboard.png)

#### 阶段 3：伪造 isAccessibilityTool 绕过受限拦截并自点击完成确认

* **行为序列与强迫交互**：
  1. 样本在无障碍配置中伪造 `android:isAccessibilityTool="true"` 系统辅助功能工具属性，规避 Android 13+ 的受限设置拦截与风险提示。
  2. 一旦用户触发开关确认流程，样本在授权瞬间直接利用无障碍服务事件自动点击确认弹窗按钮，完成自身权限与后续高危授权的自动放行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外文字话术。

#### 阶段 4：权限批量自授权、设备管理防卸载与银行窃密

* **行为序列与强迫交互**：
  1. 获得无障碍完全控制权后，样本结合声明的 `BIND_DEVICE_ADMIN`（防卸载）、`MediaProjection`（录屏/截屏）、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES` 及 `READ_CONTACTS` 等 35 项权限，对设备内的目标金融与社交应用实施覆盖窃密、凭证截取及持久化驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳标准 DEX 结构**：本地 APK（`1,498,395` 字节）仅含 1 个未加壳 `classes.dex`（`1,992,880` 字节），无商用加壳特征；AndroidManifest 声明 `35` 项权限，明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN` 与 `MediaProjection`。
* **远端 Base64 HTML 压栈演进**：将原本本地硬编码的诱导弹窗内容改为远端下发 Base64 编码 HTML 并以浮层形式压栈在系统设置之上，逃避离线静态文本扫描。
* **多维身份与属性伪装**：结合 `10` 款常用应用动态图标别名、`android:isAccessibilityTool="true"` 伪造声明及 `"If accessibility permission has been on, please turn off then turn on."` 误导性描述，配合 `3s` 轮询重拉与授权瞬间自点击实现高隐蔽强迫授权。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无外部网页链接（本档案基于本地静态逆向与真机 UTG 实测取证生成）
* **真实下载样本**：
  * SHA-256：`d2b5dd74b5950953028cabf5d62c40366b14a2e803fb091500c6b6826f03f95e`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Ermac_d2b5dd74b5950953.apk`
