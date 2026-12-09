# [sample] BTMobRat_com.browserstack.uiautomation_93bef013（BTMobRat 双阶段投递架构：`com.browserstack.uiautomation` 异形字伪装安装器与二阶段主木马拆解）

* **攻击类型**：移动银行木马 / 远控木马（RAT） × 双阶段 Dropper 分拆投递 × 跨文字异形字品牌混淆 × Android 13–15 受限设置规避
* **活跃时间与地区**：2025 年首次捕获（MalwareBazaar 样本池） · 面向葡语/跨语种用户群体（以巴西等流媒体应用 `Cine TV` 为诱饵主题） · 一阶段样本指标：`17,076,574` 字节、350 个 ZIP 条目、`classes.dex` 仅 `5,168` 字节、`targetSdk=35`
* **涉事软件与样本**：一阶段 Dropper 显示名 `'сіⲛе тѵ'`（混用西里尔与科普特异形字伪装 `Cine TV`） · 一阶段包名 `com.browserstack.uiautomation`（冒用云测平台 BrowserStack 包名） · 一阶段签名证书 `android@android.com`（公开 AOSP 测试密钥，`2008-02-29`） · 关联二阶段主木马包名 `app.logic.system`（显示名 `Cine TV`，SHA-256 前缀 `87bb19f159db`，`targetSdk=34`，AOSP 测试密钥 `2008-07-23`） · 恶意家族 `BTMobRat` · 一阶段权限 `REQUEST_INSTALL_PACKAGES`、`BIND_VPN_SERVICE`、`BLUETOOTH_ADMIN`、`MODIFY_AUDIO_SETTINGS` 等 · SHA-256 `93bef013bd47f5c73e8d0a8a0dda731b88c1210c9d95802ac22ca88bb464730e` · 本地样本总库 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/BTMobRat_93bef013bd47_93bef013bd47f5c73e8d0a8a0dda731b88c1210c9d95802ac22ca88bb464730e.zip` · `样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/BTMobRat_93bef013bd47f5c7.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：跨文字异形字流媒体伪装与极简一阶段安装

* **行为序列与强迫交互**：
  1. 攻击者将流媒体诱饵名称 `Cine TV` 替换为由西里尔字母（`с/і/е/т`）与科普特字母（`ⲛ/ѵ`）混排构成的异形字 `'сіⲛе тѵ'`，同时将 APK 包名伪装为著名自动化测试平台 `com.browserstack.uiautomation`，降低用户与静态名称校验的警觉。
  2. 一阶段 APK 以 `targetSdk=35` 构建，刻意保持极简权限面：声明 `REQUEST_INSTALL_PACKAGES`、`BIND_VPN_SERVICE`、`BLUETOOTH_ADMIN`、`MODIFY_AUDIO_SETTINGS` 等权限，完全不申报无障碍服务与悬浮窗权限，以极小化 `5,168` 字节桩 `classes.dex` 规避商店或端侧初筛。
* **真实诱骗原话 / 界面文案**：

> **【一阶段应用跨文字同形字伪装标识】**
> * 桌面应用名称：`"сіⲛе тѵ"`（以西里尔字符 `с/і/е/т` 与科普特字符 `ⲛ/ѵ` 视觉冒充 `"Cine TV"`）

#### 阶段 2：假应用更新诱导放行「安装未知应用」并投递二阶段载荷

* **行为序列与强迫交互**：
  1. 受害者启动一阶段安装器后，Dropper 在更新引导流程中调用 `REQUEST_INSTALL_PACKAGES`，诱导受害者允许当前来源安装未知应用并释放内嵌加密资产中的二阶段主木马载荷（关联包 `app.logic.system`，还原显示名为清晰拉丁字符 `Cine TV`）。
  2. 通过「低权限 Session/Installer 外壳先落地，再引导安装高权二阶段包」的分拆架构，攻击者借用受限设置绕过路径，使二阶段载荷在 Android 13–15 设备上更顺畅地进入无障碍授权流程。
* **真实诱骗原话 / 界面文案**：

> **【二阶段载荷释放后应用标识】**
> * 还原显示名称：`"Cine TV"`（关联二阶段主包 `app.logic.system`）

#### 阶段 3：二阶段载荷激活全事件无障碍、悬浮窗与设备管理器

* **行为序列与强迫交互**：
  1. 关联二阶段主木马 `app.logic.system`（`87bb19f159db`）上线后权限集中爆发，同时申报 `SYSTEM_ALERT_WINDOW`、`CAMERA`、`POST_NOTIFICATIONS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`AccessibilityService` 与 `DeviceAdmin`。
  2. 其无障碍配置 `res/xml/hammervizzxgakfqr.xml` 将 `accessibilityEventTypes` 与 `accessibilityFeedbackType` 均设为 `0xFFFFFFFF`，并将 `notificationTimeout` 设为 `0`，同时开启 `canRetrieveWindowContent="true"`、`canRequestTouchExplorationMode="true"` 与 `canRequestEnhancedWebAccessibility="true"`，实现零延迟全屏键击与界面事件监听。
  3. 同时预置 `res/xml/dapm.xml` 设备管理器组件，在获权后执行持久化驻留与防卸载对抗（注：一阶段实样 `93bef013` 本身仅含 `5,168` 字节极简桩 DEX 与加密数据资产 `assets/browserstack`、`assets/browserstack.dat`，无障碍与覆盖层实体逻辑不位于一阶段明文 DEX 内）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：远控接管与银行/钱包凭据窃密

* **行为序列与强迫交互**：
  1. 依托 BTMobRat 家族远控与覆盖层能力，二阶段主木马在获得无障碍与悬浮窗授权后，对目标银行与金融应用实施界面劫持、键盘记录与凭据窃取。
  2. 一阶段安装器 `93bef013` 静态包体内部未发现明文 C2 URL、HTML 覆盖层或 UI 登录文本资产，所有二阶段及远控配置均封装在加密二进制资源与动态加载链路中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **一阶段与二阶段双包对照结构**：

| 对比维度 | 一阶段 Dropper（`93bef013bd47`） | 关联二阶段主木马（`87bb19f159db`） |
| :--- | :--- | :--- |
| **包名 / 目标 SDK** | `com.browserstack.uiautomation` / `targetSdk=35` | `app.logic.system` / `targetSdk=34` |
| **显示名混淆** | `'сіⲛе тѵ'`（西里尔 + 科普特异形字混排） | `Cine TV`（标准拉丁字符） |
| **签名证书** | AOSP 公开测试密钥 `android@android.com`（`2008-02-29`） | AOSP 公开测试密钥 `android@android.com`（`2008-07-23`） |
| **核心权限与能力** | `REQUEST_INSTALL_PACKAGES`、`BIND_VPN_SERVICE`、`BLUETOOTH_ADMIN`、`MODIFY_AUDIO_SETTINGS` 等（零无障碍、零悬浮窗） | `SYSTEM_ALERT_WINDOW`、`CAMERA`、`POST_NOTIFICATIONS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` + `AccessibilityService` + `DeviceAdmin` |
| **动态加载与混淆** | `DexClassLoader`、`InMemoryDexClassLoader` | `DexClassLoader`、`InMemoryDexClassLoader` + 大量随机词 `meta-data` 与字符串噪声（如 `pineconerudandelionhr`） |

* **一阶段安装包体实测字节结构（`93bef013`）**：
  * APK 总大小 `17,076,574` 字节，含 350 个 ZIP 条目，但唯一 `classes.dex` 仅 `5,168` 字节（典型极简安装器桩）；包内核心大体积载荷存放于 `assets/7fd2cb13.x`（32 字节）、`assets/browserstack`（379,744 字节）及 `assets/browserstack.dat`（8,050,168 字节）。
  * 静态 `AndroidManifest.xml` 不含 `BIND_ACCESSIBILITY_SERVICE`，亦无明文 URL 或本地 HTML 资源。
* **关联二阶段无障碍与设备管理 XML 配置（`87bb19f159db`）**：
  * `res/xml/hammervizzxgakfqr.xml`：`android:accessibilityEventTypes="0xFFFFFFFF"`、`android:accessibilityFeedbackType="0xFFFFFFFF"`、`android:notificationTimeout="0"`、`android:canRetrieveWindowContent="true"`、`android:canRequestTouchExplorationMode="true"`、`android:canRequestEnhancedWebAccessibility="true"`。
  * `res/xml/dapm.xml`：`device-admin` 防卸载与持久化配置。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本案为 MalwareBazaar 捕获入库二进制实样静态逆向归档）
* **真实下载样本**：
  * SHA-256：`93bef013bd47f5c73e8d0a8a0dda731b88c1210c9d95802ac22ca88bb464730e`
  * 本地样本总库（加密归档包，密码 `infected`）：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/BTMobRat_93bef013bd47_93bef013bd47f5c73e8d0a8a0dda731b88c1210c9d95802ac22ca88bb464730e.zip`
  * 本地样本总库（解包 APK）：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/BTMobRat_93bef013bd47f5c7.apk`
