# [事件] CYFIRMA拆解GhostSpy网页远控安卓木马（2025-05）：无障碍自动装包自授权、设备管理器防卸载与骨架视图绕过防截屏链

* **攻击类型**：基于 Web 控制面板的持久化 Android 远控木马（无障碍自动装包与自授权、同包名覆盖替换、Device Admin 与全屏遮罩防卸载、UI 骨架视图重构绕过银行防截屏）
* **活跃时间与地区**：2025-05-22（报告发布日期；关联推广 YouTube 频道创建于 2015-05-13） · 起源于巴西并面向多语种扩散（Web 面板提供葡萄牙语 `PT`、英语 `EN`、西班牙语 `ES`；关联 10 万+ 订阅的巴西 YouTube 演示频道与 Telegram 频道 `@brazillionspy`；报告未披露具体感染数量或涉案金额）
* **涉事软件与样本**：
  * **恶意家族**：`GhostSpy`（Web-Based Android RAT）
  * **应用包名**：`com.support.litework`（Dropper 与二阶段主载荷共享包名以执行覆盖升级）
  * **Dropper APK SHA-256**：`e9f2f6e47e071ed2a0df5c75e787b2512ba8a601e55c91ab49ea837fd7a0fc85`
  * **Main Payload APK（`update.apk`）SHA-256**：`73e647287408b2d40f53791b8a387a2f7eb6b1bba1926276e032bf2833354cc4`
  * **C2 与外传基础设施**：`https[:]//stealth[.]gstpainel[.]fun/`（Socket 实时控制地址，分析时已离线）；其余活跃 C2 端点 `37[.]60[.]233[.]14[:]3000`、`37[.]60[.]233[.]14[:]4200`、`https[:]//gsttrust[.]org`
  * **推广账号**：Telegram 频道 `@brazillionspy`（已不可访问）、其他 Telegram 演示频道及 10 万+ 订阅巴西 YouTube 频道
  * **核心类与高危权限**：`MainAccessibilityService`、`DeviceAdminReceiver`；高危权限含 `BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`（`TYPE_APPLICATION_OVERLAY`）、通话/短信/相机/麦克风/后台定位、`MASTER_CLEAR` 等系统级声明

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社交视频平台推广引流与 Dropper 假更新诱导覆盖安装

* **行为序列与强迫交互**：
  1. 运营者借助拥有超 10 万订阅者的巴西注册 YouTube 演示频道及 `@brazillionspy` 等 Telegram 频道发布功能演示视频推广 `GhostSpy`（演示中曾出现 `+55` 巴西区号 WhatsApp 通知 `"bom dia"`），诱骗受害者下载安装伪装 Dropper（`com.support.litework`）。
  2. 受害者启动 Dropper 后，屏幕弹出假冒应用更新界面；用户同意继续后，`updateApp()` 检测 `canRequestPackageInstalls()`，若未授权则跳转至系统 `MANAGE_UNKNOWN_APP_SOURCES` 页面诱导开启“安装未知应用”。
  3. 获得授权后，Dropper 调用 `copyApkFromAssets("update.apk")` 从 `assets` 释放二阶段载荷，并通过 `FileProvider` 与 `android.intent.action.VIEW` 触发安装；由于 `update.apk` 与 Dropper 采用完全相同的包名 `com.support.litework`，系统直接完成覆盖替换并消除初始 Dropper 痕迹。
* **真实诱骗原话 / 界面文案**：

> **【Dropper 假更新界面文案】**
> * `"Application update required."`（“需要更新应用程序。”）
>
> **【巴西推广频道原始简介文案（葡萄牙语）】**
> * `"A Melhor em Monitoramento e Gestão dos Seus Dispositivos!"`（“您设备监控与管理的最佳选择！”）

![阶段 1 实景（报告原图）：JADX 反编译展示 updateApp() 跳转未知来源设置并从 assets 提取安装 update.apk 的逻辑与资源结构](../../../../assets/report_screenshots/p1_perm/www-cyfirma-com-0d24885f5d_0a139a84.png)

#### 阶段 2：诱导开启无障碍服务并借虚假加载遮罩全自动放行运行时权限

* **行为序列与强迫交互**：
  1. 覆盖安装后的主载荷向受害者展示欺骗性步骤教学引导图，诱导其前往系统设置开启无障碍服务（Accessibility Service）。
  2. 一旦无障碍服务被激活，木马立即在屏幕覆盖一层虚假的 `"Loading, please wait"` 提示遮罩掩盖后台连续操作，并同步执行自动授权提权：
     * `getAutomaticallyPermission` 递归遍历 `AccessibilityNodeInfo` 节点树，匹配多语种 `android.widget.Button` 文案（如 `"Allow"`、`"While using the app"`、`"Permitir"` 等），直接调用 `performAction(AccessibilityNodeInfo.ACTION_CLICK)` 模拟点击；
     * `AllowPrims14_normal` 针对新版 Android 遍历 `MyPermissions.ALL_PERMISSIONS`，在屏幕高度 45% 至 90% 区域模拟带人类停顿间隔的点击动作，静默自授短信、通话记录、文件媒体、相机、麦克风、定位等全部敏感权限，随后进一步激活设备管理器（Device Admin）与悬浮窗（Display over other apps）权限。
* **真实诱骗原话 / 界面文案**：

> **【无障碍自授权掩护遮罩文案】**
> * `"Loading, please wait"`（“正在加载，请稍候”）
>
> **【原文转述话术】**
> * 报告指出主载荷在引导开启无障碍服务时展示欺骗性操作指引图片（deceptive instructional image），并在后续后台自动通过弹窗权限时以加载遮罩蒙蔽用户。

#### 阶段 3：Device Admin 锁定、系统弹窗劫持与 15 秒恐吓遮罩防卸载回环

* **行为序列与强迫交互**：
  1. 木马通过注册 `DeviceAdminReceiver` 激活设备管理器权限（具备锁屏甚至在低版本调用 `wipeData(0)` 远程恢复出厂设置的能力），导致常规方式难以卸载。
  2. `setStopUninstall()` 持续调用 `getRootInActiveWindow()` 监控 `com.google.android.packageinstaller`、`com.android.systemui` 与 `com.miui.home` 等界面；一旦检测到用户打开应用详情页或卸载确认弹窗（触发 `isSelectedApp`、`isUninstallApp` 或 `isAppDetail`），即协同反制：
     * `setStopUninstallApp()` 遍历节点查找多语种取消按钮（`"cancel"`、`"cancelar"`、`"iptal"`、`"取消"`）并模拟点击，静默中断卸载；
     * `makeOverlayRemoveScreen()` 调用 `WindowManager` 注入 `TYPE_APPLICATION_OVERLAY`（2032）全屏警告遮罩（包含 `overlayRemoveView`、`imgRemove`、`txtRemoveTitle`、`txtRemoveWaiting` 与 15 秒倒计时 `txtRemoveCounting`），物理阻断用户触控系统设置页直到倒计时结束。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 当受害者试图进入应用信息页或执行卸载时，全屏虚假警告弹窗声称卸载该应用将导致设备“complete data loss”（全部数据丢失），并强制显示 15 秒倒计时等待提示以恐吓并阻止移除操作。

#### 阶段 4：骨架视图重构绕过银行防截屏保护与全量监控窃密

* **行为序列与强迫交互**：
  1. 针对启用 `FLAG_SECURE` 等防截屏/防录屏保护的金融银行应用及 Google/Microsoft Authenticator 等双因素认证软件，木马调用 `printVisibleViewSkeleton()` 递归遍历 `AccessibilityNodeInfo` 控件树，根据类名哈希将其映射为 `text`、`button`、`edit` 等可读类型，提取文本/内容描述、屏幕边界矩形（`Rect`）与包名封装为 `SkeletonEntry` 列表回传，无需像素截屏即可在 Web 控制端重构完整受保护界面。
  2. 同时通过 `sendConnectDevice()`（Socket 事件 `add-new-device`）建立设备画像与持久控制通道，综合运行 `getKeyLogger()`（监听文本框输入与点击事件，通过 `sendRealtimeKeyLog()`/`sendKeyLog()` 窃取密码、聊天与银行卡号）、`startCapture()`（`MediaProjection` 录屏）、`startCaptureRequest()`（`Camera2` 后台连续偷拍）、麦克风窃听、`getAllSMS()`（查询 `content://sms/inbox`）、`getCallDetails()`（查询 `CallLog.Calls.CONTENT_URI`）、`SendAllGallery()`（事件 `all-gallery-mobile-response` 窃取相册图片）与 `onLocationManage()`（高精度 GPS 定位），并滥用无障碍能力直接执行未授权银行交易或群发钓鱼短信向外扩散。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Dropper 同包名热替换与自动化提权**：
  * Dropper 与 `assets/update.apk` 复用相同包名 `com.support.litework` 实现静默覆盖；`MainAccessibilityService` 集中声明 `KEY_LOGGER`、`MIC_MONITOR`、`FRONT_CAMERA_MONITOR`、`BACK_CAMERA_MONITOR`、`SCREEN_CLICK_MONITOR`、`SCREEN_UNLOCK_MONITOR`、`DEVICE_FORMAT` 与 `UNINSTALL_APP` 等远控指令，并结合 `AllowPrims14_normal` 与 `getAutomaticallyPermission` 实现零人工干预的全权限自动授权。
* **防卸载双保险与防截屏绕过架构**：
  * 防卸载机制将 `DeviceAdminReceiver` 提权、`setStopUninstallApp()` 自动点击“取消”按钮与 `TYPE_APPLICATION_OVERLAY` 全屏 15 秒恐吓遮罩（`makeOverlayRemoveScreen()`）结合，使非专业用户仅靠图形界面无法完成卸载。
  * `printVisibleViewSkeleton()` 通过无障碍节点树坐标与控件文本重建 `SkeletonEntry` 视图模型，从结构层绕过金融与认证类应用的屏幕保护限制，与 `onCreateSocket()` 驱动的多语种 Web 控制面板（`PT`/`EN`/`ES`）协同作业。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GhostSpy Web-Based Android RAT : Advanced Persistent RAT with Stealthy Remote Control and Uninstall Resistance - CYFIRMA](https://www.cyfirma.com/research/ghostspy-web-based-android-rat-advanced-persistent-rat-with-stealthy-remote-control-and-uninstall-resistance)
