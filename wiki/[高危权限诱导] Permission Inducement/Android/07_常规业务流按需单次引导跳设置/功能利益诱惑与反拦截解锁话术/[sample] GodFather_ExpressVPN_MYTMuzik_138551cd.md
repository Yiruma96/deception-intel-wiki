# [sample] GodFather（com.expressvpn.vpn / 138551cd）跨品牌三重伪装劫持 ExpressVPN 包名与 Viber 无障碍类样本逆向剖析

* **攻击类型**：Android 高危权限诱导 · 跨品牌三重身份拼贴伪装、无障碍专属遮屏与录屏控屏木马（GodFather 家族）
* **活跃时间与地区**：2023-02-01 在野捕获（MalwareBazaar 来源）· 桌面伪装为土耳其热门音乐下载工具 `MYT Müzik`；单包档案未单独披露具体感染量与涉案金额
* **涉事软件与样本**：桌面伪装应用名 `MYT Müzik`；包名盗用 `com.expressvpn.vpn`（ExpressVPN）；无障碍服务类名盗用 `com.viber.voip.InputService`（Viber）；恶意家族 `GodFather`；`minSdk=26 -> targetSdk=31`（体积 `6.10 MB`，未加壳单 DEX `5,888,076` 字节）；伪造通用签名证书 `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US`；Manifest 声明 22–23 项权限（初始统计 22 项，清单全量实测 23 项），包含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES`、通知监听、电池白名单及国产 ROM 权限 `OPPO_COMPONENT_SAFE`；DEX 命中 `AccessibilityNodeInfo`、`MediaProjection`、`createVirtualDisplay`、`a11y_dispatch_gesture`、`type_accessibility_overlay`、`keyguard_pin_check`、`mediaprojection_capture`、`virtual_display`、`package_installer_session`；SHA-256 `138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/GodFather_138551cd9676_138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GodFather_138551cd96762283.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：跨品牌三重拼贴伪装与音乐工具诱饵落地

* **行为序列与强迫交互**：
  1. 攻击者构建了罕见的「跨品牌三重身份拼贴」伪装 APK：包名直接盗用知名 VPN 软件 `com.expressvpn.vpn`，应用桌面图标与名称则冒充土耳其流行音乐下载应用 `MYT Müzik`，而清单注册的无障碍服务类名又冒用通讯应用 Viber 的 `com.viber.voip.InputService`。
  2. APK 采用通用默认签名证书字段（`CN=Android`, `android@android.com`），借助 `MYT Müzik` 的影音工具身份诱骗用户侧载安装。
* **真实诱骗原话 / 界面文案**：原文未披露安装投递阶段具体社工引流话术。

#### 阶段 2：影音使用条件绑定、跨窗催权与 ROM 适配降级引导

* **行为序列与强迫交互**：
  1. 启动伪装音乐应用后，样本将核心功能解锁与无障碍权限、后台常驻权限强行绑定，诱导用户跳转至系统无障碍设置列表开启伪装的 `com.viber.voip.InputService`。
  2. 当部分定制 Android ROM 因系统设置页 Activity 路径差异导致自动深链跳转失败时，样本内部字符串触发手动配置降级提示文案，指示用户自行前往系统设置完成配置。
  3. 同步通过通知监听、电池白名单弹窗（忽略电池优化以维持后台运行）以及申请国产厂商权限 `OPPO_COMPONENT_SAFE`，避免在定制系统后台被查杀并持续在设置页上方压栈展示跨窗催权提示。
* **真实诱骗原话 / 界面文案**：

> **【本样本内置系统设置路径差异降级兜底引导文案】**
> * `"Could not find the default accessibility settings activity. Please configure..."`（无法找到默认无障碍设置页面。请手动配置……）

![阶段 2 实景（同机制系统界面参照）：以影音功能强绑无障碍 9 步真机 UTG（Streaming Video Optimization 样本）为参照，展示弹出 Attention 诱导框声称必须启用服务才能继续播放、跳转 Accessibility 列表、请求完全控制设备及拒权后循环重弹阻断流程](../../../../assets/samples/android/0a5a317859cc_utg_storyboard.png)

![阶段 2 实景（同机制系统界面参照）：以跨窗顶部通知与后台常驻弹窗序列（Install-app 样本）为参照，展示在系统设置列表页上方压栈叠加 Update / Attention required 白色通知卡片，中央同步弹出 Let app always run in background? 电池白名单授权框](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 3：无障碍层免悬浮窗遮屏与多维控屏窃密

* **行为序列与强迫交互**：
  1. 一旦用户开启无障碍服务，木马不仅可使用 `SYSTEM_ALERT_WINDOW`，还可调用 `TYPE_ACCESSIBILITY_OVERLAY`（`type_accessibility_overlay`）直接利用无障碍图层遮蔽屏幕，绕过部分常规悬浮窗管控。
  2. 结合 `a11y_dispatch_gesture` 手势自动化点击、`mediaprojection_capture` 屏幕录制与 `createVirtualDisplay` / `virtual_display` 虚拟显示创建，在后台窃取目标金融应用的敏感凭据与屏幕画面。
  3. 配合 `keyguard_pin_check` 锁屏密码侦测、`READ_CONTACTS`、`QUERY_ALL_PACKAGES`、通知监听及 `package_installer_session`（应用安装会话），持续收集设备上下文并支持后续二次载荷释放。
* **真实诱骗原话 / 界面文案**：原文未披露后台窃密覆盖层具体钓鱼话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳单 DEX 与清单实测**：APK 体积 `6.10 MB`，未采用商用加壳，包含 1 个未加密 DEX（`5,888,076` 字节）；`minSdk=26 -> targetSdk=31`，Manifest 全量实测声明 23 项权限（初始统计 22 项），包含国产厂商定制权限 `OPPO_COMPONENT_SAFE`。
* **跨品牌组件冲突特征**：
  * 包名：`com.expressvpn.vpn`（ExpressVPN）
  * 应用显示名：`MYT Müzik`
  * 无障碍服务类：`com.viber.voip.InputService`（Viber）
  * 签名证书：`Email Address: android@android.com, CN=Android, OU=Android, O=Android, L=Mountain View, ST=California, Country=US`
* **10 类高敏 DEX API 与组件命中**：明文检出 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES`、`MediaProjection`、`createVirtualDisplay`、`a11y_dispatch_gesture`、`type_accessibility_overlay`、`keyguard_pin_check`、`mediaprojection_capture`、`virtual_display`、`package_installer_session`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇为 MalwareBazaar 在野捕获单包实测逆向归档；关联父级事件：`[事件] GodFather 2025新型虚拟化安卓银行木马在沙箱容器内运行真银行App劫持.md`）
* **真实下载样本**：
  * **来源平台**：MalwareBazaar（捕获日期 `2023-02-01`）
  * **SHA-256**：`138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4`
  * **本地样本总库路径**：
    * [GodFather_138551cd9676...zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/GodFather_138551cd9676_138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4.zip)（密码 `infected`）
    * [GodFather_138551cd96762283.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GodFather_138551cd96762283.apk)
  * **原始调研归档路径**：
    * [138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/138551cd96762283/138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4.apk)
    * [138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4.zip)（密码 `infected`）
