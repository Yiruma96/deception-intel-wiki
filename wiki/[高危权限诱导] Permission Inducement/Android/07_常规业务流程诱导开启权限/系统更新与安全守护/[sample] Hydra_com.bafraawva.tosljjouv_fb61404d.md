# [sample] Hydra 银行木马伪装 Play Store 诱导全量无障碍与 6 项设备管理器权限（com.bafraawva.tosljjouv / fb61404d）

* **攻击类型**：高危权限诱导 · Android 银行木马伪装应用商店诱导开启按键过滤无障碍服务与全满设备管理器策略
* **活跃时间与地区**：2024 年首次捕获 · 面向欧洲 `Hydra` 银行木马目标地区（包内混杂无关简体中文资产用于静态干扰；原文未披露具体感染规模与涉案金额）
* **涉事软件与样本**：
  * **恶意家族**：`Hydra`（隶属事件 `[事件] Hydra安卓银行木马借应用商店文档扫描工具诱导无障碍权限`）
  * **伪装应用与包名**：显示名 `Play Store`，包名 `com.bafraawva.tosljjouv`（故意将 `targetSdk` 设为 `29` 以规避 Android 11+ 存储与权限限制）
  * **核心特权组件**：`com.bafraawva.tosljjouv.bot.components.injects.system.InjAccessibilityService`（无障碍服务）、`com.bafraawva.tosljjouv.bot.HelperAdmin`（设备管理器）
  * **高危能力与权限面**：无障碍全量事件监听（`0xFFFFFFFF`）、极速回传（`notificationTimeout="1"`）、窗口内容读取（`canRetrieveWindowContent="true"`）、按键流过滤（`canRequestFilterKeyEvents="true"`）、模拟手势（`canPerformGestures="true"`）；设备管理器集齐 `<encrypted-storage/>`、`<reset-password/>`、`<force-lock/>`、`<limit-password/>`、`<watch-login/>`、`<wipe-data/>` 全部 6 项破坏性策略；另含 `ACTION_NOTIFICATION_LISTENER_SETTINGS` 通知监听跳转、`KeyguardManager` 及 `DexClassLoader`
  * **SHA-256**：`fb61404d33ac0737ff718c80082abdbf5bd9883ac5683c9f50dd71728d1805e3`
  * **样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hydra_fb61404d33ac_fb61404d33ac0737ff718c80082abdbf5bd9883ac5683c9f50dd71728d1805e3.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hydra_fb61404d33ac0737.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与侧载安装

* **行为序列与强迫交互**：
  1. 受害者通过外部钓鱼页面被诱导下载并安装伪装为 `Play Store` 的安装包（包名 `com.bafraawva.tosljjouv`，`targetSdk` 压低至 `29`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段钓鱼落地页具体话术。

#### 阶段 2：伪装应用商店弹窗诱导开启无障碍服务

* **行为序列与强迫交互**：
  1. 应用启动后展示白底引导页面，顶部使用彩色 Google Play 图标冒充官方应用商店 `Play Store`。
  2. 页面声称“为了使最新版本的 Play Store 正常工作，必须启用无障碍功能”，并列出分步操作指引，诱导用户点击底部蓝色 `GO TO SETTINGS` 按钮跳转至系统无障碍设置开启 `InjAccessibilityService`。
* **真实诱骗原话 / 界面文案**：

> **【假冒 Play Store 四步无障碍引导页文案】**
> * `"In order for the latest version of Play Store to work, you will need to enable accessibility. Please follow the steps below:"`（为了使最新版本的 Play Store 正常工作，您需要启用无障碍功能。请按照以下步骤操作：）
> * `"Step 1 - Go to “Settings”"`（第 1 步 - 前往“设置”）
> * `"Step 2 - Open “Accessibility”"`（第 2 步 - 打开“无障碍”）
> * `"Step 3 - Open “Installed Services”"`（第 3 步 - 打开“已安装的服务”）
> * `"Step 4 - Turn “Play Store” on"`（第 4 步 - 开启“Play Store”）
> * `"GO TO SETTINGS"`（前往设置）

![阶段 2 实景（本机实拍）：伪造 Google Play 图标与四步无障碍引导页及底部 GO TO SETTINGS 按钮](../../../../assets/samples/android/fb61404d33ac_emu_step1.png)

#### 阶段 3：设备管理器提权与通知监听授权

* **行为序列与强迫交互**：
  1. 样本通过 `HelperAdmin` 注册 `DeviceAdminReceiver`，并配置包含全部 6 项高危控制策略的设备管理器策略清单（`res/xml/viazkqgucggvmr.xml`），在触发 `ACTION_ADD_DEVICE_ADMIN` 系统激活界面时诱导用户授予重置锁屏密码、强制锁屏及擦除数据权限以实现强防卸载。
  2. 同步调用 `ACTION_NOTIFICATION_LISTENER_SETTINGS` 跳转至系统通知使用权设置页，诱导用户放行通知栏读取权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内额外引导话术。

![阶段 3 实景（同序列系统目标权限页参照）：Android 系统「Activate device admin app」设备管理器激活确认页及擦除数据、锁屏控制策略流转示例](../../../../assets/samples/android/0b16d4a64734_utg_storyboard.png)

#### 阶段 4：覆盖层注入、按键/验证码截流与锁机控制

* **行为序列与强迫交互**：
  1. 一旦 `InjAccessibilityService` 启用，木马凭借 `canRequestFilterKeyEvents="true"` 拦截软/硬键盘输入流，并以 `notificationTimeout="1"` 实现 1 毫秒级事件回传与 `canPerformGestures="true"` 自动点击。
  2. 结合 `bot.components.injects` 银行覆盖层注入框架与通知监听截流短信/通知验证码，同时依托 `KeyguardManager` 及集齐 `<wipe-data/>`、`<reset-password/>`、`<force-lock/>` 的设备管理器权限阻断卸载并实现锁机控制。
* **真实诱骗原话 / 界面文案**：原文未披露后续银行覆盖层页面具体文本。

---

### 真实样本静态逆向与代码对抗特征

* **关键 XML 特权配置（无障碍全量监听 + 全满 6 项设备管理器策略）**：

```xml
<!-- res/xml/dqsoiogzfovhop.xml -->
<accessibility-service
    android:accessibilityEventTypes="0xFFFFFFFF"
    android:accessibilityFeedbackType="0x00000010"
    android:notificationTimeout="1"
    android:accessibilityFlags="0x00000034"
    android:canRetrieveWindowContent="true"
    android:canRequestFilterKeyEvents="true"
    android:canPerformGestures="true" />

<!-- res/xml/viazkqgucggvmr.xml -->
<device-admin>
  <uses-policies>
    <encrypted-storage/>
    <reset-password/>
    <force-lock/>
    <limit-password/>
    <watch-login/>
    <wipe-data/>
  </uses-policies>
</device-admin>
```

* **包体架构与静态反分析特征**：
  * 类名 `com.bafraawva.tosljjouv.bot.components.injects.system.InjAccessibilityService` 直接暴露 `Hydra` 银行木马 `bot.components.injects` 注入框架架构，结合 `DexClassLoader` 动态加载扩展载荷。
  * **非标准 ZIP 压缩对抗**：实测落盘包体大小 `4,488,031` 字节、共 `473` 个 ZIP 条目，含单 `classes.dex`、无原生 `.so` 库及 v1 签名文件 `META-INF/ANDROID.RSA`，其首条目采用非标准压缩方法 `0x8646`，直接导致常规静态解包工具报错中断，规避静态清单与字节码展开。
  * **无关中文业务资产混淆**：`assets/ai_config.txt` 塞入简体中文 OCR 翻译配置（`"拍照转文字"` / `"拍照翻译"` / `"对话翻译"`），`assets/code.json` 塞入带中文拼音的国家区号表（`"安哥拉"`、`"pinyin": ["an","ge","la"]`），与欧洲 `Hydra` 银行木马业务无关，用于稀释静态资产特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本档案依据既有深度逆向档案、真机/模拟器运行截屏与本地归档样本结构化重整）
* **真实下载样本**：
  * SHA-256：`fb61404d33ac0737ff718c80082abdbf5bd9883ac5683c9f50dd71728d1805e3`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hydra_fb61404d33ac_fb61404d33ac0737ff718c80082abdbf5bd9883ac5683c9f50dd71728d1805e3.zip`（密码 `infected`）及 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hydra_fb61404d33ac0737.apk`
  * 扩展落盘路径：`corpus/samples/unpacked/fb61404d33ac0737/fb61404d33ac0737ff718c80082abdbf5bd9883ac5683c9f50dd71728d1805e3.apk` 与 `corpus/samples/raw/fb61404d33ac0737ff718c80082abdbf5bd9883ac5683c9f50dd71728d1805e3.zip`
