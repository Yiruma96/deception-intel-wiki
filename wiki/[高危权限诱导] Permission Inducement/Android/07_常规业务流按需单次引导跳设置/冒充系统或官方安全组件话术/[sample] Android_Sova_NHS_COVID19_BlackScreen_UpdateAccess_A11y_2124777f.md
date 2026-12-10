# [sample] Sova 银行木马仿冒英国国家医疗服务 NHS COVID-19 黑屏掩护与无障碍诱导样本分析

* **攻击类型**：高危权限诱导 · Android 无障碍服务劫持与银行/Cookie 窃密（仿冒公共卫生权威机构 `NHS COVID-19` + 温和授权话术诱骗无障碍与通知权限 + 黑屏调暗亮度静默掩护后台窃密）
* **活跃时间与地区**：2021 年 11 月 9 日首次捕获（来源 `live_malwarebazaar`，目标指向英国公共卫生防疫应用场景；未披露具体受害者感染数量与涉案金额）
* **涉事软件与样本**：
  * **伪装应用名称**：`NHS COVID-19`（无障碍服务显示标签同为 `NHS COVID-19`）
  * **包名**：`com.cngegvutkpq.fixfsdf.hdn`（随机生成三段无意义包名，与权威公卫应用完全不符）
  * **签名证书**：泄露的 AOSP 测试密钥（`leaked-aosp-testkey`）
  * **恶意家族**：`Sova`（Android 银行与 Cookie 窃密木马）
  * **声明与命中高危权限/原语**：声明 21 项权限（含无障碍服务 `BIND_ACCESSIBILITY_SERVICE`、通知监听权限 `a11y=1 + notif=1`、读取联系人 `READ_CONTACTS`、读取/接收/发送短信 `READ_SMS` / `RECEIVE_SMS` / `SEND_SMS` 及悬浮窗 `SYSTEM_ALERT_WINDOW`）；DEX 命中 `screen_brightness_zero`、`keyguard_pin_check`、`webview_js_interface`、`dynamic_dex_loader` 与 `AccessibilityNodeInfo`
  * **样本大小与 SHA-256**：`5,511,659` 字节 · `2124777f710199d4051c9d67185dc4dbb55252d65b57642222eee444c5c06d88`
  * **本地样本总库路径**：
    * 原始归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Sova_2124777f7101_2124777f710199d4051c9d67185dc4dbb55252d65b57642222eee444c5c06d88.zip`
    * 解包样本：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Sova_2124777f710199d4.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒英国公共卫生机构 NHS COVID-19 诱骗侧载

* **行为序列与强迫交互**：
  1. `Sova` 木马借疫情期间英国国家医疗服务体系（NHS）防疫通行证更新需求，伪装为官方应用 `NHS COVID-19` 诱导用户侧载安装。
  2. 尽管界面与服务标签均使用 `NHS COVID-19` 权威名称，但其底层包名为随机生成的 `com.cngegvutkpq.fixfsdf.hdn`，且采用公开泄露的 AOSP 测试证书签名。
* **真实诱骗原话 / 界面文案**：原文未披露引流落地面具体话术，应用展示标签为 `"NHS COVID-19"`。

#### 阶段 2：借“更新应用访问权限”温和弹窗诱导开启无障碍与通知权限

* **行为序列与强迫交互**：
  1. 应用启动后并不采用恐吓式告警，而是利用单步显性借口弹窗将高危无障碍授权包装为常规的“更新健康码应用权限”步骤（`Update app accesses`），降低用户戒心。
  2. 诱导用户点击前往系统无障碍设置列表，开启名为 `NHS COVID-19` 的无障碍服务，并同步索取通知监听权限与短信/联系人访问能力。
* **真实诱骗原话 / 界面文案**：

> **【ARSC 资源提取的无障碍诱导弹窗与服务标签原文】**
> * 弹窗标题（`enable_accessibility_title`）：`"Update app accesses"`（更新应用访问权限）
> * 弹窗正文（`enable_accessibility_message`）：`"Enable access for \"NHS COVID-19\""`（为“NHS COVID-19”启用访问权限）
> * 无障碍服务标签（`accessibility_service_label`）：`"NHS COVID-19"`

#### 阶段 3：调用 `screen_brightness_zero` 黑屏调暗掩护后台窃密与 2FA 劫持

* **行为序列与强迫交互**：
  1. 一旦获得无障碍权限与通知/短信权限，`Sova` 调用 DEX 中的 `screen_brightness_zero` 原语将设备屏幕亮度拉低至全黑，伪装为“已息屏/黑屏”状态以规避受害者察觉。
  2. 在黑屏掩护下，木马通过无障碍节点读写（`AccessibilityNodeInfo`）自动化操作网银界面，并结合 `keyguard_pin_check`、`webview_js_interface`（向 WebView 注入脚本抓取会话 Cookie）与 `dynamic_dex_loader`（动态加载 DEX 模块），在后台窃取网银凭据、会话 Cookie 以及通过短信和通知拦截获取的 2FA 一次性验证码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增界面诱导话术。

---

### 真实样本静态逆向与代码对抗特征

* **ARSC 与 Manifest 伪装特征**：
  * **公卫权威社工与随机包名背离**：`accessibility_service_label`、`enable_accessibility_title`、`enable_accessibility_message` 均在包内 ARSC 资源明文可读，将 `NHS COVID-19` 绑定至 `Update app accesses` 温和升级语境，与随机三段包名 `com.cngegvutkpq.fixfsdf.hdn` 及泄露 AOSP 测试密钥形成显著身份错配。
* **DEX 高危原语与资产结构**：
  * **黑屏掩护与动态载荷**：样本为未加壳标准 APK（包含 1 个未加壳 DEX 与 8 份内嵌 HTML/JS 资产），DEX 明文命中 `screen_brightness_zero`、`keyguard_pin_check`、`webview_js_interface`、`dynamic_dex_loader`、`AccessibilityService`、`AccessibilityNodeInfo`、`BIND_ACCESSIBILITY_SERVICE`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 与 `SYSTEM_ALERT_WINDOW`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为在野恶意 APK 样本静态逆向分析档案（捕获来源：`live_malwarebazaar`，无独立公开厂商博客链接）
* **真实下载样本**：
  * **样本 SHA-256**：`2124777f710199d4051c9d67185dc4dbb55252d65b57642222eee444c5c06d88`
  * **样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Sova_2124777f7101_2124777f710199d4051c9d67185dc4dbb55252d65b57642222eee444c5c06d88.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Sova_2124777f710199d4.apk`
  * **关联主事件档案**：`[事件] 假冒新冠追踪应用CORONA TAKIP以应用激活批准伪装无障碍并四步教唆关闭Play Protect.md`
