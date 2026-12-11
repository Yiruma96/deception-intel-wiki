# [sample] Android 银行木马 TeaBot 伪装 OCR 工具 PDF AI: TEXT RECOGNISER 诱开无障碍实样分析（9f2d916b）

* **攻击类型**：高危权限诱导 · 伪装 PDF/OCR 生产力工具高仿系统无障碍菜单诱导授权与动态加载木马窃密
* **活跃时间与地区**：2021 年 7 月 17 日首次捕获归档 · 面向全球多地区金融用户（隶属 TeaBot / Anatsa 多波次投毒活动，相关战役累计波及逾 831 家金融机构）
* **涉事软件与样本**：
  * **恶意家族**：TeaBot（又名 Anatsa）
  * **伪装应用名称与包名**：`PDF AI: TEXT RECOGNISER`（`com.zzvk.elxxjqz`）
  * **签名证书**：泄露的 AOSP 测试密钥（`leaked-aosp-testkey`）
  * **高危权限与组件**：AndroidManifest 共声明 31 项权限（核心诱饵聚焦 17 项权限足迹且开启无障碍 `a11y=1`，暂不声明设备管理与通知监听），实测命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`
  * **混杂商业 SDK 端点**：高德定位 SDK 域名（`abroad.apilocate.amap.com`、`cgicol.amap.com`）
  * **本地实样 SHA-256 与路径**：`9f2d916b1e0ee486f5a49e3e9887eae59dbdca0a554139ae9a4dc8edc2f12de0`（体积 `2,896,783` 字节；本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/TeaBot_(Anatsa)_9f2d916b1e0e_9f2d916b1e0ee486f5a49e3e9887eae59dbdca0a554139ae9a4dc8edc2f12de0.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TeaBot_(Anatsa)_9f2d916b1e0ee486.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装 OCR 生产力工具诱导下载安装

* **行为序列与强迫交互**：
  1. 攻击者沿用 TeaBot / Anatsa 家族常见的高转化率生产力工具伪装策略，将样本包装为免费 PDF 文字识别工具 `PDF AI: TEXT RECOGNISER`（`com.zzvk.elxxjqz`）诱导受害者下载安装。
  2. 为降低安全扫描与用户警觉，样本在表面权限与包体特征上采取精简降噪策略，暂不申报高噪音的设备管理器（Device Admin）与通知监听权限，并在 DEX 中混入高德定位商业 SDK 端点模拟合规商业应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：应用内高仿系统无障碍菜单引导授权

* **行为序列与强迫交互**：
  1. 应用运行后，以「PDF OCR 工具需要读取屏幕文字内容」的强相关性借口为逻辑掩护，在 `PDF AI: TEXT RECOGNISER` 内部直接渲染高仿 Android 系统 `Accessibility` 设置界面的诱导页。
  2. 界面中伪造列出 `Visibility enhancements`、`Hearing enhancements`、`Interaction and dexterity`、`Advanced settings`、`Installed services`（显示 `5 services`）、`About Accessibility` 等系统设置条目，并在屏幕底部压置深色提示条，配合醒目的灰色圆形右箭头悬浮按钮引导用户点击进入下一步授权操作。
* **真实诱骗原话 / 界面文案**：

> **【高仿系统无障碍页面顶部栏与系统条目伪造文案】**
> * `"PDF AI: TEXT RECOGNISER"` / `"Accessibility"`
> * `"Visibility enhancements — Change size, contrast, and colour to meet your needs."`
> * `"Hearing enhancements — Adjust the audio to help your hearing, or use alternatives like text."`
> * `"Interaction and dexterity — Enhance or replace touch interactions and other controls."`
> * `"Advanced settings — Manage Direct access and other advanced functions."`
> * `"Installed services — 5 services"`
>
> **【页面底部强提示引导文案】**
> * `"Tooltip: You need enable Accessibility"`（「提示：您需要启用无障碍功能」）

![阶段 2 实景（本机实拍）：`PDF AI: TEXT RECOGNISER`（`9f2d916b1e0e`）应用内渲染高仿 Android Accessibility 设置列表，底部展示「Tooltip: You need enable Accessibility」提示及圆形右箭头引导按钮](../../../../assets/samples/android/9f2d916b1e0e_emu_step1.png)

#### 阶段 3：跳转系统无障碍列表诱导勾选完全控制权

* **行为序列与强迫交互**：
  1. 用户按应用内高仿菜单与箭头指引点击后，被引导跳转至真实的 Android 系统 `Accessibility` 服务列表。
  2. 受害者在系统列表中点选对应服务并确认系统弹出的 `Allow full control of your device?` 高危授权框后，木马即获得屏幕内容读取、窗口状态监听与模拟点击操控能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用侧额外自建弹窗话术，交互由阶段 2 引导跳转至系统原生无障碍列表与授权框完成。

![阶段 3 实景（同序列系统机制参照）：从应用引导跳转 Android 系统 Accessibility 服务列表，进入服务详情并弹出「Allow ... to have full control of your device?」系统无障碍授权确认框流转参照](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 4：动态加载核心载荷与银行凭据/PIN/短信 2FA 窃取

* **行为序列与强迫交互**：
  1. 在获得无障碍授权后，样本并不将核心窃密逻辑静态暴露于初始 DEX 中，而是通过 `dynamic_dex_loader` 在运行期动态加载二阶段 `TeaBot` 核心载荷。
  2. 载荷加载后利用内嵌的 7 份 HTML/JS 资产及 `webview_js_interface` 对目标网银应用实施覆盖钓鱼，同时借助 `keyguard_pin_check` 探测与窃取设备锁屏 PIN 码，并结合 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 权限截获短信双因素认证（2FA）验证码，完成账号凭据收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体覆盖层或窃密页面文案。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳单 DEX 结构与权限清单特征**：
  * 本地 APK 字节级取证显示，样本含 1 个未加壳标准 DEX（总计 `3,791,936` 字节），无商用加壳特征；`AndroidManifest.xml` 共声明 31 项权限，实测命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`。
  * 样本核心诱导形态聚焦精简权限足迹（`a11y=1`）而刻意暂缓声明设备管理与通知监听等高噪音权限，以规避早期静态筛选。
* **商业 SDK 混杂降噪与动态载荷机制**：
  * **商业 SDK 填充**：DEX 中刻意混入高德定位 SDK（`abroad.apilocate.amap.com`、`cgicol.amap.com`），模拟正常工具软件的第三方组件构成以稀释恶意静态特征。
  * **核心恶意原语**：DEX 字节明文命中 `dynamic_dex_loader`（动态加载二阶段核心模块）、`keyguard_pin_check`（锁屏 PIN 采集校验）与 `webview_js_interface`（WebView JS 桥接注入）；包内另嵌有 7 份 HTML/JS 资产用于后续覆盖层投递。
  * **签名特征**：APK 使用公开泄露的 AOSP 测试密钥（`leaked-aosp-testkey`）签名。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本实样来源于 MalwareBazaar 在野样本库采集与本地静态/动态取证归档（关联事件脉络参见本地主事件档案：[Anatsa TeaBot 借 Play 商店 PDF 与清理工具热更新波及 831 家金融机构](../../01_%E5%86%B7%E5%90%AF%E5%8A%A8%E9%A6%96%E5%B1%8F%E9%9B%B6%E4%B8%9A%E5%8A%A1%E5%BC%BA%E6%8B%89%E8%AE%BE%E7%BD%AE/%E5%86%92%E5%85%85%E7%B3%BB%E7%BB%9F%E6%88%96%E5%AE%98%E6%96%B9%E5%AE%89%E5%85%A8%E7%BB%84%E4%BB%B6%E8%AF%9D%E6%9C%AF/%5B%E4%BA%8B%E4%BB%B6%5D%20Anatsa%20TeaBot%E5%80%9FPlay%E5%95%86%E5%BA%97PDF%E4%B8%8E%E6%B8%85%E7%90%86%E5%B7%A5%E5%85%B7%E7%83%AD%E6%9B%B4%E6%96%B0%E6%B3%A2%E5%8F%8A831%E5%AE%B6%E9%87%91%E8%9E%8D%E6%9C%BA%E6%9E%84.md)）。
* **真实下载样本**：
  * [MalwareBazaar: 9f2d916b1e0ee486](https://bazaar.abuse.ch/sample/9f2d916b1e0ee486f5a49e3e9887eae59dbdca0a554139ae9a4dc8edc2f12de0/) | SHA-256: `9f2d916b1e0ee486f5a49e3e9887eae59dbdca0a554139ae9a4dc8edc2f12de0` | 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/TeaBot_(Anatsa)_9f2d916b1e0e_9f2d916b1e0ee486f5a49e3e9887eae59dbdca0a554139ae9a4dc8edc2f12de0.zip`; `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TeaBot_(Anatsa)_9f2d916b1e0ee486.apk`
