# [sample] Anatsa（com.clnvyokcv.bgvpowkic / 262e1c40）假 PDF Reader: Update 与大厂资产混杂木马样本

* **攻击类型**：Android 高危权限诱导 · 两阶段假更新侧载、大厂资产混杂与维护遮罩银行木马（Anatsa / TeaBot 家族）
* **活跃时间与地区**：2025 年捕获（关联 Anatsa 2025 北美波次假 PDF 阅读器事件）；具体感染量与涉案金额原文未单独披露
* **涉事软件与样本**：
  * **伪装应用与包名**：`PDF Reader: Update`（包名 `com.clnvyokcv.bgvpowkic`；同批次降级变体 `4760b9a471c0` 伪装为 `Android System` 且降级至 `targetSdk=28`）
  * **恶意家族**：`Anatsa / TeaBot`
  * **SDK 与证书**：`targetSdk=31`；本地落盘包签名证书为 `META-INF/ANDROID.RSA`
  * **注册无障碍服务与核心能力（原报告剖析记录）**：`com.clnvyokcv.bgvpowkic.UIDNwaidobaWIODb`（绑定 `res/xml/asclllservizio.xml`，声明 `android:isAccessibilityTool="true"`）；DEX 关键 API 含 `DexClassLoader`、`KeyguardManager`、`WebView.addJavascriptInterface`（注：本地磁盘 APK 因压缩条目使用不受支持的压缩方法，自动化清单解析报 `'That compression method is not supported'`，未能直接从离线字节还原清单权限与无障碍声明）
  * **混杂诱饵与模板资产**：`assets/easygo.json`（指向 `com.sina.news`）、`assets/PlayerIdToWeiboIdMapTable.json`、`assets/ad_fullscreen_splash.json`（变体 `4760b9a471c0` 混入 `assets/ksad_idc.json`）；本地落盘实测含 5 份 HTML/JS 模板（`fontsize_setting_template.html`、`performance.html`、`error_auth.html`、`timepollyfill.js`、`404.html`）
  * **完整 SHA-256**：`262e1c40fb33ac2cfb766cb277505f6ebdf0851252a33a83859a3bfb3e54af8c`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Anatsa_262e1c40fb33_262e1c40fb33ac2cfb766cb277505f6ebdf0851252a33a83859a3bfb3e54af8c.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anatsa_262e1c40fb33ac2c.apk`

---

### 攻击链路完整还原

#### 阶段 1：一阶段官方商店 Dropper 引流

* **行为序列与强迫交互**：
  1. 攻击者先在官方应用商店上架看似正常的文档/PDF 阅读器作为一阶段释放器（Dropper），借正常功能积累安装量以规避安装前安全拦截。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：假更新弹窗诱导侧载与未知来源放行

* **行为序列与强迫交互**：
  1. 一阶段应用在运行期向受害者弹出强制更新提示，推送名为 `PDF Reader: Update`（包名 `com.clnvyokcv.bgvpowkic`）的二阶段安装包。
  2. 引导用户在系统安全拦截界面点选进入「Install unknown apps（安装未知应用）」设置页，手动开启 `Allow from this source`（允许来自此来源的应用）开关，再确认安装二阶段载荷，借会话安装器流转规避 Android 13+ 受限设置灰显限制。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 一阶段 PDF 阅读器运行期弹出「强制更新提示」，引导用户下载并确认安装名为 `PDF Reader: Update` 的二阶段更新安装包。

![阶段 2 实景（同机制真实参照）：系统安装器拦截后诱导用户跳转设置放行「Allow from this source」未知来源开关并确认安装内嵌二阶段载荷的真机 UTG 参照](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 3：端内强迫交互与无障碍服务全权接管

* **行为序列与强迫交互**：
  1. 二阶段包冷启动后，向用户提示必须开启无障碍服务才能完成 PDF 组件升级，诱导用户跳转系统无障碍设置页并打开 `PDF Reader: Update` 开关。
  2. 据原样本逆向分析，其无障碍配置文件 `res/xml/asclllservizio.xml` 伪声明 `android:isAccessibilityTool="true"`（冒充残障辅助工具），同时申请 `0xFFFFFFFF` 全事件监听、窗口内容读取与手势模拟，且未提供任何合规功能描述。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 二阶段包冷启动阶段提示「完成 PDF 组件升级需开启服务」，诱导受害者进入系统无障碍设置打开 `PDF Reader: Update` 开关。

![阶段 3 实景（同机制真实参照）：以工具或媒体播放功能升级/继续使用为借口诱导跳转系统无障碍设置并触发完全控制授权框的真机 UTG 参照](../../../../assets/samples/android/0a5a317859cc_utg_storyboard.png)

#### 阶段 4：维护遮罩掩护后台自动转账（ATS）

* **行为序列与强迫交互**：
  1. 样本监测欧美手机银行 App 在前台启动后，通过 `DexClassLoader` 动态加载银行覆盖与自动转账（ATS）模块，结合 `KeyguardManager` 检测锁屏状态并采集解锁凭据。
  2. 通过 `WebView.addJavascriptInterface` 注入仿冒登录页，或在银行交易界面上弹出全屏 `"Scheduled Maintenance"` 维护遮罩遮挡受害者视线，同时借 `canPerformGestures="true"` 在后台自动填单发起转账。
* **真实诱骗原话 / 界面文案**：

> **【银行覆盖层全屏维护遮罩文案】**
> * `"Scheduled Maintenance: We are currently enhancing our services..."`（计划维护：我们当前正在升级服务……）

---

### 真实样本静态逆向与代码对抗特征

* **无障碍 XML 配置（原报告剖析记录）**：

```xml
<accessibility-service
    xmlns:android="http://schemas.android.com/apk/res/android"
    android:accessibilityEventTypes="0xFFFFFFFF"
    android:accessibilityFeedbackType="0x00000008"
    android:accessibilityFlags="0x00000053"
    android:canRetrieveWindowContent="true"
    android:canPerformGestures="true"
    android:isAccessibilityTool="true" />
```

  * **机制要点**：绑定服务名 `com.clnvyokcv.bgvpowkic.UIDNwaidobaWIODb` 与配置文件 `res/xml/asclllservizio.xml`，违规硬写 Android 12+ 专属于残障辅助应用的 `android:isAccessibilityTool="true"`，并开启全事件监听（`0xFFFFFFFF`）、窗口内容抓取（`canRetrieveWindowContent="true"`）与自动手势模拟（`canPerformGestures="true"`）。
* **资源投毒与反静态特征对抗**：样本 `assets/` 中混入大量无关中国商业 App 静态资源碎片（包括 `assets/easygo.json` 指向 `com.sina.news`、`assets/PlayerIdToWeiboIdMapTable.json`、`assets/ad_fullscreen_splash.json`；同源变体 `4760b9a471c0` 混入快手广告 SDK `assets/ksad_idc.json`），用以稀释静态资产指纹特征；核心窃密模块通过 `DexClassLoader` 延迟加载。
* **本地磁盘结构与压缩解析边界**：实测落盘 APK 共含 `127` 个 ZIP 条目、单一 `classes.dex`、无 `.so` 文件，签名证书为 `META-INF/ANDROID.RSA`，内嵌 5 份 HTML/JS 模板资产（`fontsize_setting_template.html`、`performance.html`、`error_auth.html`、`timepollyfill.js`、`404.html`）；因压缩条目使用了常规工具不支持的压缩方法（报错 `'That compression method is not supported'`），自动化字节扫描无法直接解析其清单权限与无障碍声明。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [http://schemas.android.com/apk/res/android](http://schemas.android.com/apk/res/android)（Android XML 命名空间参考，见于样本无障碍配置）
  * （关联父级事件：`[事件] Anatsa 2025北美波次假PDF阅读器Scheduled Maintenance维护遮罩自动转账.md`）
* **真实下载样本**：
  * **来源平台**：MalwareBazaar
  * **SHA-256**：`262e1c40fb33ac2cfb766cb277505f6ebdf0851252a33a83859a3bfb3e54af8c`
  * **本地归档路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Anatsa_262e1c40fb33_262e1c40fb33ac2cfb766cb277505f6ebdf0851252a33a83859a3bfb3e54af8c.zip`（密码 `infected`）
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anatsa_262e1c40fb33ac2c.apk`
