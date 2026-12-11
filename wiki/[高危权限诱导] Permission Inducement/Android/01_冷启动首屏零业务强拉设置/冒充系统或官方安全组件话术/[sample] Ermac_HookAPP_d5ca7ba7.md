# [sample] Ermac 银行木马伪装 Chrome 更新服务借冷启动全屏 WebView 与十品牌动态变脸诱导开启无障碍案（HookAPP / d5ca7ba7）

* **攻击类型**：高危权限诱导 · Android 无障碍服务（`AccessibilityService`）劫持与全屏 WebView 阻塞诱骗
* **活跃时间与地区**：2024-05-01（MalwareBazaar 捕获，属 ERMAC 安卓银行木马集群样本；单包档案未单独披露受害地区与感染量）
* **涉事软件与样本**：伪装服务 `Chrome Update Service`（桌面应用名 `HookAPP`），内置 10 个大厂图标动态变脸别名（Facebook、Google Play、Gmail、Contacts、WhatsApp、YouTube、Chrome、Instagram、TikTok、Telegram）；包名 `com.camavoyaxiwokocu.huvusuwi`；SDK 范围 `minSdk=27 -> targetSdk=29`；签名证书 `Common Name: mogo, Organization: zegu, Country: US`；恶意家族 `Ermac`；Manifest 声明 35 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS` 等，DEX 含 `MediaProjection`、手势派发、USSD 呼叫转移、`role_sms_default` 默认短信抢占等高敏能力）；SHA-256 `d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9`；样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Ermac_d5ca7ba75cfb_d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Ermac_d5ca7ba75cfb8fd7.apk`（原归档本地实测路径 `C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d5ca7ba75cfb8fd7\d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动强阻断与假冒 Chrome 更新全屏 WebView 诱导

* **行为序列与强迫交互**：
  1. 安装包静态注册 11 个 Launcher 入口（含主入口 `HookAPP` 与 10 个可在运行期动态切换伪装身份的大厂应用别名）。
  2. 用户首次冷启动后，样本零步触发全屏阻塞流程：通过 `WindowManager` 拉起全屏 WebView，渲染运行期经 Base64 解密（`zebajima.G` / `mitivucobiza`）还原的本地 HTML 页面，冒充 `"Chrome Update Service"` 要求开启服务，并同步在状态栏顶部常驻显示 `"HookAPP"` / `"Enable Chrome Update Service"` 通知横幅。
* **真实诱骗原话 / 界面文案**：

> **【全屏 WebView 伪装身份与顶部常驻通知横幅】**
> * `"Chrome Update Service"`（直译：Chrome 更新服务）
> * `"Enable Chrome Update Service"`（直译：启用 Chrome 更新服务）

#### 阶段 2：跳转系统无障碍设置、伪造工具白名单标识与完全控制授权

* **行为序列与强迫交互**：
  1. 引导页面直接拉起系统无障碍设置页（`ACCESSIBILITY_SETTINGS`），并在系统页面底部叠加悬浮指引遮罩，指示用户在 `DOWNLOADED APPS` 列表中点击名为 `HookAPPService` 的服务（附带鱼钩图标）。
  2. 进入 `HookAPPService` 服务详情页后，界面呈现 `Use HookAPPService` 开关与 `HookAPPService shortcut`（`Hold volume keys`）快捷方式，并通过系统说明区域文案诱导用户若曾开启则先关闭再重新开启。
  3. 用户开启开关时，系统弹出高危授权确认框 `"Allow HookAPPService to have full control of your device?"`，列明 `"View and control screen"` 与 `"View and perform actions"` 两项完全控制能力，提供 `Allow` 与 `Deny` 选项。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务详情页说明文案（`android:description`）】**
> * `"If accessibility permission has been on, please turn off then turn on."`（直译：如果无障碍权限已开启，请先关闭然后再开启。）

![阶段 2 实景（本机实拍）：系统无障碍列表页中显示 HookAPPService (Off)，顶部持续驻留 HookAPP 通知横幅“Enable Chrome Update Service”](../../../../assets/samples/android/d5ca7ba75cfb_raw_frame.png)

![阶段 2 实景（本机实拍）：7 步真机 UTG 完整流转记录，包括无障碍列表页、HookAPPService 详情页“turn off then turn on”诱导文案、系统完全控制确认框及点击 Deny 后返回桌面通知横幅持续驻留](../../../../assets/samples/android/d5ca7ba75cfb_utg_storyboard.png)

#### 阶段 3：拒权后定时重拉循环与通知横幅持续滞留

* **行为序列与强迫交互**：
  1. 若用户在系统确认框点击 `Deny` 拒绝授权，真机 UTG 在 `+2.0s` 与 `+10.5s` 返回桌面后的采样显示，`"HookAPP"` / `"Enable Chrome Update Service"` 通知横幅仍持续驻留顶部，未主动消除诱导入口。
  2. 在完整诱导循环模式下，后台通过 2 秒 / 3 秒 `Handler` 定时死循环反复重拉系统无障碍设置页并重新压栈底部悬浮指引遮罩，迫使用户完成授权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增独立话术（持续复用 `"Enable Chrome Update Service"` 通知横幅）。

#### 阶段 4：获权后权限扩张与设备接管

* **行为序列与强迫交互**：
  1. 获取无障碍完全控制权后，样本可依托其内建的高敏能力组合执行自动化手势派发、抢占默认短信角色（`role_sms_default`）、发起 USSD 呼叫转移、启动 `MediaProjection` 录屏、激活 `BIND_DEVICE_ADMIN` 设备管理器防卸载与锁屏、准备 VPN 通道以及向 `WebView` 注入 JS 桥接脚本实施凭据与金融窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **基础结构与加密载荷**：标准未加壳 APK，含 1 个明文 DEX（`1,997,880` 字节，`packer_hits` 为空）；使用 `zebajima.G` / `mitivucobiza` 在运行期对内嵌 Base64 编码的假 `"Chrome Update Service"` WebView HTML 页面进行解密渲染。
* **无障碍配置伪造与异常引导**：无障碍配置文件显式伪造 `android:isAccessibilityTool="true"` 试图冒充视障辅助工具；`android:description` 填入 `"If accessibility permission has been on, please turn off then turn on."` 诱导用户反复开关触发服务重新绑定。
* **11 入口动态图标变脸**：Manifest 注册 11 个 Launcher 入口，其中包含 10 个可在运行期按需切换的大厂品牌 `activity-alias`（Facebook、Google Play、Gmail、Contacts、WhatsApp、YouTube、Chrome、Instagram、TikTok、Telegram）。
* **DEX 高敏能力与权限命中**：Manifest 声明 35 项权限，Manifest 与 DEX 明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`（`mediaprojection_capture`）、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、手势派发、USSD 呼叫转移、默认短信抢占（`role_sms_default`）、设备锁屏、VPN 准备与 `WebView` JS 桥接注入。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页链接（本篇为本地静态取证与真机 UTG 实测单包档案，关联母事件 `wiki/[高危权限诱导] Permission Inducement/[事件] ERMAC安卓银行木马伪装快递与浏览器更新借首屏阻塞弹窗骗取无障碍权限批量自授权案.md`）
* **真实下载样本**：
  * 样本 SHA-256：`d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Ermac_d5ca7ba75cfb_d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Ermac_d5ca7ba75cfb8fd7.apk`
  * 原归档本地实体与真机 UTG 目录：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d5ca7ba75cfb8fd7\d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9.apk`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Ermac__d5ca7ba75c`
