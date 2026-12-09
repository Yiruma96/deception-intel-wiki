# [sample] Anatsa（com.kazdahlus.wnzomrdkv / 90c41e52）假 PDF AI 插件与华为 HMS 诱饵资产样本

* **攻击类型**：Android 高危权限诱导 · 假办公 AI 插件伪装与动态加载木马（Anatsa / TeaBot 家族）
* **活跃时间与地区**：2024-01-10 首次捕获（关联 Anatsa 2025 北美波次假 PDF 阅读器事件）；具体地域分布、感染量与涉案金额原文未单独披露
* **涉事软件与样本**：
  * **伪装应用与包名**：`PDF AI: Add-on`（包名 `com.kazdahlus.wnzomrdkv`）
  * **恶意家族**：`Anatsa / TeaBot`
  * **SDK 与体量**：`minSdk=24 -> targetSdk=28`，文件大小 `3,359,905` 字节
  * **签名证书**：AOSP 公开测试签名（包内实测证书条目 `META-INF/ANDROID.RSA`）
  * **权限与能力记录**：原样本记录含匿名无障碍服务与 `17` 项权限（`SYSTEM_ALERT_WINDOW`、完整 `READ/RECEIVE/SEND/WRITE_SMS`、`REQUEST_DELETE_PACKAGES`、`QUERY_ALL_PACKAGES`），DEX 命中 `dynamic_dex_loader`、`keyguard_pin_check`、`webview_js_interface`（注：离线压缩条目异常导致常规静态清单解析受阻，但真机动态实采界面已确证其运行期无障碍诱导页面）
  * **良性掩护资产（12 份）**：`assets/grs_sdk_global_route_config_opendevicesdk.json`、`grs_sdk_server_config.json`、`assets/MgmiWebViewJavascriptBridge.js` 及多国语言列表 JSON
  * **完整 SHA-256**：`90c41e52f5ac57b8bd056313063acadc753d44fb97c45c2dc58d4972fe9f9f21`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Anatsa_90c41e52f5ac_90c41e52f5ac57b8bd056313063acadc753d44fb97c45c2dc58d4972fe9f9f21.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anatsa_90c41e52f5ac57b8.apk`

---

### 攻击链路完整还原

#### 阶段 1：办公 AI 插件伪装与投放

* **行为序列与强迫交互**：
  1. 攻击者紧跟 AI 办公工具热点，将恶意安装包伪装为 `PDF AI: Add-on`（包名 `com.kazdahlus.wnzomrdkv`），以 PDF 文档处理与 AI 辅助插件名义诱骗用户下载安装。
  2. 安装包采用 `minSdk=24 -> targetSdk=28` 与 AOSP 公开测试签名打包，以规避高版本 Android 系统的部分运行时限制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：安装期良性资产混杂掩护

* **行为序列与强迫交互**：
  1. 样本在 `assets/` 目录中混入华为 HMS 路由配置文件（`grs_sdk_global_route_config_opendevicesdk.json`、`grs_sdk_server_config.json`）、`MgmiWebViewJavascriptBridge.js` 及多国语言列表 JSON 等 12 份良性资产，用于稀释静态检测可疑度。
  2. 部分 ZIP 压缩条目采用常规工具不支持的压缩方法，对安装前或离线自动化清单解析造成干扰。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内无障碍权限强迫诱导

* **行为序列与强迫交互**：
  1. 应用启动后将用户引导至系统 `Accessibility`（无障碍）设置页面，界面顶部显示应用标题 `PDF AI: Add-on`。
  2. 在系统无障碍设置主列表下方弹出红色提示条与大型灰色右向箭头浮层，直接指向 `Installed apps`（已安装应用）入口并提示用户必须开启无障碍服务。
  3. 用户点入 `Downloaded apps`（已下载的应用）列表后，可见 `PDF AI: Add-on` 处于 `Off` 状态，诱导用户手动点选并开启其无障碍控制权限。
* **真实诱骗原话 / 界面文案**：

> **【真机实采界面诱导提示文案】**
> * `"Tooltip: You need to enable Accessibility"`（提示：你需要启用无障碍服务）
> * `"You need to enable Accessibility"`（你需要启用无障碍服务）

![阶段 3 实景（本机实拍）：PDF AI: Add-on 引导跳转至系统无障碍设置页，并以红色提示条「Tooltip: You need to enable Accessibility」与箭头浮层指向已安装应用列表](../../../../assets/samples/android/90c41e52f5ac_emu_step1.png)

![阶段 3 实景（本机实拍）：系统无障碍设置的 Downloaded apps 列表中显示处于 Off 状态的 PDF AI: Add-on 服务入口](../../../../assets/samples/android/90c41e52f5ac_emu_step2.png)

#### 阶段 4：动态载荷加载与窃密能力部署

* **行为序列与强迫交互**：
  1. 原样本逆向记录显示，在获取无障碍、悬浮窗（`SYSTEM_ALERT_WINDOW`）及完整短信读写/收发（`READ/RECEIVE/SEND/WRITE_SMS`）等权限后，样本通过 `dynamic_dex_loader` 延迟加载真实银行覆盖与维护遮罩载荷。
  2. 结合 `keyguard_pin_check`、`webview_js_interface`、`REQUEST_DELETE_PACKAGES` 与 `QUERY_ALL_PACKAGES` 等能力，为后续银行目标识别、锁屏侦测、钓鱼覆盖与防卸载提供支撑（本单包原始档案未进一步展开具体受害人转账金额与银行明细）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **包体结构与签名特征**：本地实测 APK 共含 `103` 个条目、单一 `classes.dex`，无 `.so` 原生库文件，签名证书条目为 `META-INF/ANDROID.RSA`（AOSP 公开测试签名）。
* **大厂 SDK 资产混杂**：内嵌 12 份良性诱饵文件，包含华为 HMS 路由配置 `assets/grs_sdk_global_route_config_opendevicesdk.json`、`grs_sdk_server_config.json`、`assets/MgmiWebViewJavascriptBridge.js` 及多国语言列表 JSON。
* **对抗解析异常**：ZIP 条目使用常规静态分析工具不支持的压缩方法，导致离线清单解析报 `'That compression method is not supported'`，需结合动态运行画面与静态资产特征交叉确认其无障碍诱导行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * （本篇为本地捕获单包实样档案，无新增外部网页报告链接；关联父级事件：`[事件] Anatsa 2025北美波次假PDF阅读器Scheduled Maintenance维护遮罩自动转账.md`）
* **真实下载样本**：
  * **SHA-256**：`90c41e52f5ac57b8bd056313063acadc753d44fb97c45c2dc58d4972fe9f9f21`
  * **本地归档路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Anatsa_90c41e52f5ac_90c41e52f5ac57b8bd056313063acadc753d44fb97c45c2dc58d4972fe9f9f21.zip`（密码 `infected`）
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anatsa_90c41e52f5ac57b8.apk`
