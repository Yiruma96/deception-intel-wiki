# [事件] Black Hat Asia 14系统拆解Android无浏览器点按劫持、划屏劫持与无拨号权限诱骗拨号界面重构攻击

* **攻击类型**：Android 界面重构攻击（UI Redressing）· 无浏览器点按劫持（Browserless Tapjacking）、划屏劫持（Strokejacking）、未授权主屏导航攻击（Unauthorized Home Screen Navigation Attack）及无拨号权限诱骗拨号
* **活跃时间与地区**：2014 年 3 月（Black Hat Asia 2014 披露；报告追溯 2002 年界面重构概念发现、2008 年点击劫持定名及 2009 年底移动端拨号类恶意软件回潮，并引用 Gartner 2011 年 11 月统计 2012 年 Android 占 66.4% / iOS 占 19.1%、2013 年 Android 占 78.4% / iOS 占 15.6% 等全球数据） · 全球 Android 设备（报告亦提及 1999 年 7 月德国电信宽带普及背景）
* **涉事软件与样本**：演示平台覆盖 Android 2.3.3、Android 4.0 及移动端 Firefox、Chrome、Opera、Safari、Internet Explorer 浏览器；报告以 WhatsApp Messenger 所需敏感权限（GPS/网络定位、发送 SMS/MMS 短信、直接拨打电话、麦克风录音、读取联系人数据）作对比基线，论证不声明拨号权限的恶意应用同样可利用 Android 原生通知消息（Notification）与多步手势透传实现拨号、删改联系人（4 次触控手势）、开启非官方市场应用安装（5 次触控手势）及恢复出厂设置擦除设备（6 次触控手势）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：权限极简伪装与潜伏部署

* **行为序列与强迫交互**：
  1. 攻击者构建不申请敏感拨号权限（如 `CALL_PHONE`）或高危系统设置权限的木马应用，规避用户及应用商店在安装环节对电话拨号、短信发送、通讯录修改等高危权限组合的戒心。
  2. 研究指出自 2009 年底起，移动端成为新型拨号类恶意软件（Dialers）的目标载体；一旦此类低权限应用进驻设备，即可脱离 Web 浏览器环境，直接在 Android 原生桌面与系统应用栈中发起无浏览器（Browserless）UI Redressing 攻击。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：底层拉起目标应用与前景伪装通知叠层

* **行为序列与强迫交互**：
  1. 恶意应用利用 Android 允许一个应用打开另一个应用的机制，在后台或底层拉起目标系统应用（例如系统电话拨号界面、联系人管理界面、应用设置或系统恢复界面）。
  2. 与此同时，恶意应用在前景创建一个外观酷似正常应用界面的系统通知或提示消息窗（Notification Message），遮蔽或重构用户对底层真实目标应用的视觉感知。
  3. 当用户在该前景伪装通知/消息区域执行正常触控手势时，Android 系统会将该触控事件直接穿透（passed through）到底层正在运行的目标应用窗口上。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：单步点按透传与「未授权主屏导航」多步手势收割

* **行为序列与强迫交互**：
  1. **基础无浏览器攻击原语**：利用前景色块/通知遮罩与底层目标窗口的坐标对齐，恶意应用可在零相应权限声明下，将用户的单次或预设位置点击直接映射到底层功能按钮，实施预设号码拨号（Predefined phone calls）、原生浏览器调用（Native browser utilization）、联系人数据篡改（Contact data manipulation）、触控手势记录（Touch gestures logging）以及后台静默安装应用（Installing applications in the background，报告标注该项在后续版本中已修复 `FIXED`）。
  2. **未授权主屏导航攻击（Unauthorized home screen navigation attack）**：针对需要连续多步交互才能完成的敏感系统操作，攻击者不再局限于单次拉起拨号界面，而是通过连续诱骗受害者做出多次屏幕触控手势，逐步驱动底层受控界面完成深层导航与确认：
     * **删除联系人数据（Delete contact data）**：仅需诱骗受害者执行 **4 次触控手势（4 touch gestures）** 即可完成联系人删除。
     * **开启非官方市场应用安装权限（Allow the installation of non-Market applications）**：仅需在应用设置路径中诱骗 **5 次触控手势（5 touch gestures）** 即可打开未知来源安装开关。
     * **触发恢复出厂设置擦除设备（Wipe via "Factory Reset"）**：仅需诱骗 **6 次触控手势（6 touch gestures）** 即可完成全机数据擦除确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：浏览器端移植原语补充与触控过滤失效面

* **行为序列与强迫交互**：
  1. 在移动端浏览器场景中，报告同时实测了传统 Web UI Redressing 攻击向 Android（Firefox、Chrome、Opera、Safari、IE）的移植效果：凡支持 Frames、CSS 与 JavaScript 的移动端浏览器均受经典点击劫持（Classic Clickjacking）、Classjacking 与划屏劫持（Strokejacking）影响；依赖 HTML5 等特定浏览器特性的嵌套点击劫持（Nested Clickjacking）、文件劫持（Filejacking）、Tabnabbing、内容提取（Content extraction）、事件复用（Event-recycling）与 SVG 遮罩（SVG maskings）可跨端复用，而光标劫持（Cursorjacking）、双次点击劫持（Double Clickjacking）及 Cookiejacking 则属于不可移植攻击。
  2. 针对系统原生界面穿透，Android 虽自 2.2 以上版本起提供 `setFilterTouchesWhenObscured()` 方法及 `android:filterTouchesWhenObscured` XML 属性以在视图被遮挡时阻断触控，但该防线**默认未开启（Not enabled by default）**且在 Android 2.2 及更低版本中不可用，致使未显式启用该属性的拨号、设置与三方应用在遮罩穿透下毫无防备。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [UI Redressing Attacks on Android Devices Revisited - Black Hat Asia 14](https://blackhat.com/docs/asia-14/materials/Niemietz/Asia-14-Niemietz-UI-Redressing-Attacks-On-Android-Devices-Revisited.pdf)
