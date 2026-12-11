# [sample] GodFather（com.infosoft.docutain / 9dfb5b4a）高仿 Google Play Protect 扫描页与三星深链定位无障碍木马逆向剖析

* **攻击类型**：Android 高危权限诱导 · 像素级高仿安全扫描页伪装、OEM 深链高亮定位、15 秒轮询重拉与 VNC 远控木马（GodFather 家族）
* **活跃时间与地区**：2023 年在野捕获（本地样本库实测归档）· 代码内置三星与华为机型专项适配分支；单包档案未单独披露具体波及区域、感染量与涉案金额
* **涉事软件与样本**：伪装桌面名与无障碍服务名 `Android Protect`（高仿 Google Play Protect）；包名 `com.infosoft.docutain`（体积 `12,008,461` 字节，未加壳 8 DEX 共 `22,474,492` 字节）；恶意家族 `GodFather`；无障碍服务类名 `com.spotify.music.InputService`（伪装进 Spotify 命名空间，复用开源 VNC 输入服务）；能力位 `canRetrieveWindowContent=True`、`canPerformGestures=True`、`isAccessibilityTool=False`；Manifest 声明 19 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`CALL_PHONE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 及 `MediaProjection`；SHA-256 `9dfb5b4ad9aac36c2d7fbb93f8668faa819cb0df16f4a55d00f1cdda89c9a6d2`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GodFather_9dfb5b4ad9aac36c.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：像素级复刻 Google Play Protect 安全扫描页诱骗

* **行为序列与强迫交互**：
  1. 恶意应用在桌面上冒充官方系统安全组件 `Android Protect`，底层却绑定无关包名 `com.infosoft.docutain`。
  2. 用户启动应用后，入口组件 `datamediaGrenadian` 加载 `res/layout/activity_play.xml`，使用 `GifImageView` 动效与 `guard1~guard6` 图标伪造“最近扫描的应用”列表（展示 Chrome、Gmail、YouTube、Drive、Photos、Maps 等系统常用应用及 `+20 more`）。
  3. 界面原样抄写 Google Play Protect 官方提示，告知用户「尚未扫描」并引导点击中间的 `Scan` 按钮。
* **真实诱骗原话 / 界面文案**：

> **【高仿 Google Play Protect 扫描页界面原文（真机实采）】**
> * `"Android Protect"`
> * `"No harmful apps found"`（未发现有害应用）
> * `"Android protect hasn't scanned yet"`（Android Protect 尚未扫描）
> * `"Scan"`（扫描）
> * `"Recently scanned apps"` / `"+20 more"` / `"Apps have not been scanned yet"`（最近扫描的应用 / 另外 20 个 / 应用尚未扫描）
> * `"Android Protect regularly checks your apps and device for harmful behavior. You'll be notified of any security risks found."`（Android Protect 会定期检查您的应用和设备是否存在有害行为。如果发现任何安全风险，您将会收到通知。）

![阶段 1 实景（本机实拍）：高仿 Google Play Protect 白色安全页，顶部标题 Android Protect，中央显示手机防护盾图标、No harmful apps found 与 Android protect hasn't scanned yet，诱导点击 Scan 按钮](../../../../assets/samples/android/9dfb5b4ad9aa_raw_frame.png)

#### 阶段 2：伪扫描触发 OEM 深链高亮定位与跨窗通知催权

* **行为序列与强迫交互**：
  1. 用户点击 `Scan` 按钮后，应用完全不执行安全扫描，而是直接调用 `elsewardsreacquaintance.checkAccess()` 检测无障碍服务状态。
  2. 检测到未开启时，调用 `access_intent` 跳转系统无障碍列表——在三星机型上优先尝试拉起 `com.samsung.accessibility.installed_service`，并向系统设置 `Intent` 注入 `:settings:fragment_args_key="com.infosoft.docutain/com.spotify.music.InputService"`，令系统列表自动滚动并高亮选中 `Android Protect` 条目。
  3. 在系统设置页面上方持续压栈展示跨窗通知横幅与居中 Toast（`"Please activate for updates to be active"`），催促用户点开服务详情页启用 `Android Protect` 开关。
* **真实诱骗原话 / 界面文案**：

> **【跨窗通知横幅催权原话（真机实采与字符串取证）】**
> * `"Android Protect"` / `"Please activate for updates to be active"`（Android Protect / 请激活以使更新生效）
> * 本地化中文横幅文案：`「手机正受Android Protect保护 / 请激活以使更新生效」`

![阶段 2 实景（本机实拍）：真机 UTG 7 帧全链路实采，依次展示伪造 Android Protect 扫描页、跳转系统 Accessibility 列表并高亮 Android Protect 条目、顶部持续叠加 Please activate for updates to be active 横幅、服务详情页及拒权返回 +2.0s 后自动重拉无障碍设置页（RELAUNCHED_A11Y_SETTINGS）](../../../../assets/samples/android/9dfb5b4ad9aa_utg_storyboard.png)

#### 阶段 3：15 秒定时后台巡检与拒权重拉死循环

* **行为序列与强迫交互**：
  1. 后台定时服务 `transectionhipjoint$1` 按设备识别逻辑 `DEVICE()==0/1/2/3` 及华为机型判断函数 `HUW_VERSION()` 适配不同 OEM 固件，并结合 `startAlarm(15000)` 每 15 秒周期复查无障碍开启状态。
  2. 真机 UTG 动态实测显示，当用户在系统无障碍列表或服务详情页拒绝授权并返回后，应用在 `+2.0s` 内立即触发 `RELAUNCHED_A11Y_SETTINGS` 自动重新拉起无障碍设置页持续施压，不提供合法跳过或降级路径。
* **真实诱骗原话 / 界面文案**：循环重拉期间持续在顶部推送前述 `"Please activate for updates to be active"` 通知横幅。

#### 阶段 4：WebSocket VNC 远控接管与设备管理器防卸载

* **行为序列与强迫交互**：
  1. 一旦受害者开启名为 `Android Protect`（服务类 `com.spotify.music.InputService`）的无障碍服务，木马立即建立 `WebSocketConnection`（标签 `"Grabber"`）与远端控制端通信。
  2. 依托 `canRetrieveWindowContent=True`、`canPerformGestures=True` 及 `Postdiocletiannonserious` 中对 `switch_widget` 与 `action_button` 控件的自动点击定位逻辑，木马可实施远程手势操控、`MediaProjection` 录屏及 `CALL_PHONE`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES` 数据窃取。
  3. 同步诱导或利用无障碍辅助激活 `BIND_DEVICE_ADMIN`（设备管理器）权限，阻止用户卸载或撤销授权。
* **真实诱骗原话 / 界面文案**：原文未披露远控窃密阶段新增钓鱼话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳多 DEX 与控制流平坦化**：APK 体积 `12,008,461` 字节，无商用加壳特征，包含 8 个未加密 DEX 文件（共 `22,474,492` 字节）；部分类方法采用控制流平坦化混淆，但诱导链字符串与关键调用明文可读。
* **清单权限与无障碍能力位**：`AndroidManifest.xml` 声明 19 项权限，明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`SYSTEM_ALERT_WINDOW`、`CALL_PHONE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`。无障碍服务 `com.spotify.music.InputService` 能力位为 `canRetrieveWindowContent=True`、`canPerformGestures=True`、`isAccessibilityTool=False`，监听范围全局通配。
* **关键代码与深链锚点**：
  * 伪造界面入口：`com.infosoft.docutain.datamediaGrenadian.onCreate` / `$3.onClick` 加载 `res/layout/activity_play.xml`（`GifImageView` + `guard1~guard6`）。
  * 权限检查与深链参数：`elsewardsreacquaintance.checkAccess()`、`access_intent` 针对三星尝试 `com.samsung.accessibility.installed_service` 并注入 `:settings:fragment_args_key="com.infosoft.docutain/com.spotify.music.InputService"`。
  * 后台定时与 OEM 分支：`transectionhipjoint$1.run` 调用 `DEVICE()`、`HUW_VERSION()` 与 `startAlarm(15000)`。
  * 远控与自点击：`WebSocketConnection`（TAG `"Grabber"`）及 `Postdiocletiannonserious` 定位 `switch_widget` / `action_button`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇为本地样本库单包实测逆向归档；关联父级事件：`[事件] GodFather 2025新型虚拟化安卓银行木马在沙箱容器内运行真银行App劫持.md`）
* **真实下载样本**：
  * **SHA-256**：`9dfb5b4ad9aac36c2d7fbb93f8668faa819cb0df16f4a55d00f1cdda89c9a6d2`
  * **本地样本总库路径**：
    * [GodFather_9dfb5b4ad9aac36c.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GodFather_9dfb5b4ad9aac36c.apk)
  * **原始调研归档与真机 UTG 目录**：
    * [GodFather__9dfb5b4ad9.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GodFather__9dfb5b4ad9.apk)
    * [GodFather__9dfb5b4ad9](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/GodFather__9dfb5b4ad9)
