# [sample] Android Hook（Chrome Update）伪装浏览器更新与默认短信/设备管理器劫持银行木马样本

* **攻击类型**：高危权限诱导（Android 银行木马 / 假浏览器更新伪装 / 默认短信应用接管、设备管理器防卸载与混淆 HTML 覆盖层注入）
* **活跃时间与地区**：2025 年 1 月 9 日首次在野捕获（源自 `MalwareBazaar_Live_2026` 样本库；属于 `Hook` 家族在野活跃变种）
* **涉事软件与样本**：伪装桌面应用名 `Chrome Update`（原始投递文件名 `decrypted_2587456092053789685.tmp`） · 包名 `com.mkjvmvrwu.uwknrkfyg`（`targetSdkVersion=28`，体积 `4,692,304` 字节） · 自签证书 `META-INF/BOSNIANR.RSA`（`Common Name: Bosnianrainfall, Organizational Unit: BO, Organization: Bosnianrainfall, Locality: Bosnianrainfall, State/Province: Bosnianrainfall, Country: BO`） · 恶意家族 `Hook-Banker`（`Hook` 家族） · 历史元数据关联权限与能力包括 `33` 项权限（默认短信接管、无障碍服务 `com.guyonudojosoji.hejinayo.hoyoro.juvoyikape` 对外标签 `Chrome Update`、设备管理器、悬浮窗 `ACTION_MANAGE_OVERLAY_PERMISSION`、`REQUEST_DELETE_PACKAGES`、`QUERY_ALL_PACKAGES`、短信与通话记录读取）；注：本地解包 APK 实测 `AndroidManifest.xml` 已加密，内部包含 4 个 DEX 与 4 份混淆命名 HTML 资产（`assets/udosadqf/pwfuvjfc.html`、`assets/fuanrjfw.html` 等） · APK SHA-256 `26db08ef808409eb973a698d26ac83d99f46c8aa7fa35c96bf8140fd94cb2ca1`（加密 ZIP 归档 SHA-256 `c525ed76dbb84be9b8f2d6aa8c69b029f8ba6f313c20be5cf5e2a083f6157051`） · 本地样本总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hook-Banker_26db08ef808409eb.apk` 及 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hook-Banker_26db08ef8084_26db08ef808409eb973a698d26ac83d99f46c8aa7fa35c96bf8140fd94cb2ca1.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：随机音节包名混淆与“Chrome Update”浏览器更新伪装

* **行为序列与强迫交互**：
  1. 攻击者以 `decrypted_2587456092053789685.tmp` 等投递载体分发该 `Hook` 家族银行木马，将应用图标与显示名称伪装为官方 Chrome 浏览器更新包 `"Chrome Update"`。
  2. 为规避安全软件的包名与签名特征检测，木马内部采用无规律随机音节作为包名（`com.mkjvmvrwu.uwknrkfyg`）及服务组件类名（`com.guyonudojosoji.hejinayo.hoyoro.juvoyikape`），并使用自定义自签证书 `Bosnianrainfall` 签名及较低的 `targetSdkVersion=28` 构建。
* **真实诱骗原话 / 界面文案**：

> **【应用伪装标识】**
> * `"Chrome Update"`（应用桌面及系统授权弹窗展示名称，搭配 Chrome 图标冒充浏览器更新组件）

#### 阶段 2：冷启动即诱导设为默认短信应用以接管短信通道

* **行为序列与强迫交互**：
  1. 真机实测显示，恶意应用启动后直接在系统主屏桌面之上拉起 Android 系统级默认短信应用选择对话框，请求将 `Chrome Update` 设为默认短信应用。
  2. 对话框将带有 Chrome 图标的 `Chrome Update` 与系统原生的 `Messages (Current default)` 并列展示，诱导受害者勾选并点击 `Set as default`，一旦确认即可完全接管设备短信收发通道，用于截获银行一次性验证码（OTP）及隐藏交易告警短信。
* **真实诱骗原话 / 界面文案**：

> **【真机实测系统默认短信接管弹窗】**
> * `"Set Chrome Update as your default SMS app?"`（是否将 Chrome Update 设为您的默认短信应用？）
> * `"Chrome Update"` / `"Messages (Current default)"`（Chrome Update / 信息（当前默认））

![阶段 2 实景（本样本实拍）：Hook-Banker（26db08ef8084）在桌面环境直接弹出系统默认短信应用切换对话框，以“Chrome Update”名称与 Chrome 图标诱导用户替换系统默认 Messages](../../../../assets/samples/android/26db08ef8084_emu_step1.png)

#### 阶段 3：设备管理器激活与无障碍/悬浮窗高危授权诱导

* **行为序列与强迫交互**：
  1. 依据历史分析记录与同系列银行木马行为序列，样本进一步结合权限引导流转，诱导用户激活设备管理器（Device Admin）权限以获取擦除数据、更改锁屏密码规则、监控解锁尝试与锁屏控制权，进而建立防卸载保护。
  2. 历史样本分析同时记载，木马通过硬编码为 `Chrome Update` 的标签在系统授权页实施视觉欺骗，并配合 `ACTION_MANAGE_OVERLAY_PERMISSION` 悬浮窗权限、`REQUEST_DELETE_PACKAGES` 与通话记录权限形成多维度控制底座；在本地二进制层面，样本采用加密 `AndroidManifest.xml` 与多 DEX 混淆设计以隐藏静态权限声明细节。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（同序列系统/机制真实界面参照）：Android 系统“激活设备管理器（Activate device admin app?）”确认页流转，展示恶意软件请求擦除数据、修改锁屏密码及防卸载控制权的系统授权场景](../../../../assets/samples/android/0b16d4a64734_utg_storyboard.png)

#### 阶段 4：金融应用枚举、本地混淆 HTML 覆盖层注入与远程盗刷

* **行为序列与强迫交互**：
  1. 获权后，木马借助 `QUERY_ALL_PACKAGES` 等接口枚举设备上安装的银行及金融客户端列表，并在受害者打开目标应用时触发跨应用覆盖层注入。
  2. 攻击者预先在 APK 内嵌入多份随机混淆命名的本地 HTML 页面资产（如 `assets/udosadqf/pwfuvjfc.html`、`assets/fuanrjfw.html`），结合被接管的短信通道与远程操控能力，在真实银行界面上方弹出高仿登录或交易表单窃取账号凭据、截取 OTP 验证码并实施后台资金转移或阻挠卸载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`AndroidManifest.xml` 加密与 4 DEX 多文件结构**：对本地落盘 APK 实体（`26db08ef808409eb973a698d26ac83d99f46c8aa7fa35c96bf8140fd94cb2ca1.apk`）的二进制解析显示，包内 `AndroidManifest.xml` 已被加密处理（标准静态解析器返回 `File 'AndroidManifest.xml' is encrypted`），导致静态阶段无法直接明文提取全部声明权限与无障碍服务 XML 节点；整包共包含 472 个归档条目、4 个 DEX 文件（`classes.dex` 至 `classes4.dex`）及自定义自签证书 `META-INF/BOSNIANR.RSA`（`CN=Bosnianrainfall`）。
* **内嵌随机命名 HTML 覆盖/钓鱼资产**：静态资源扫描实测检出 4 份混淆命名的 HTML 页面资产，包括 `assets/udosadqf/pwfuvjfc.html` 与 `assets/fuanrjfw.html` 等，为运行期 WebView 钓鱼覆盖层注入提供本地载体。
* **随机音节命名对抗**：包名（`com.mkjvmvrwu.uwknrkfyg`）与内部组件类名（`com.guyonudojosoji.hejinayo.hoyoro.juvoyikape`）均采用随机音节拼接，同时对外界面呈现品牌词 `"Chrome Update"`，构成“内部随机化规避黑名单 + 对外大厂品牌视觉欺骗”的双重对抗模式。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为 `MalwareBazaar_Live_2026` 在野单包样本实证归档，无关联独立外部网页报告（所属家族主事件参考 `Hook v3` Android 银行木马）。
* **真实下载样本**：
  * 完整 SHA-256（APK）：`26db08ef808409eb973a698d26ac83d99f46c8aa7fa35c96bf8140fd94cb2ca1`
  * 完整 SHA-256（原始 ZIP 归档）：`c525ed76dbb84be9b8f2d6aa8c69b029f8ba6f313c20be5cf5e2a083f6157051`
  * 本地样本总库路径（APK）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hook-Banker_26db08ef808409eb.apk`
  * 本地样本总库路径（加密归档）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hook-Banker_26db08ef8084_26db08ef808409eb973a698d26ac83d99f46c8aa7fa35c96bf8140fd94cb2ca1.zip`
