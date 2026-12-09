# [sample] CraxsRAT 伪装「Safe Russia」一阶段强加密投递器样本（`com.uisy.cache.installertest`）

* **攻击类型**：高危权限诱导 · 伪装安全应用侧载与未知来源安装权限诱导（`CraxsRAT` Dropper）
* **活跃时间与地区**：2026-07-03 首次捕获（MalwareBazaar） · 针对俄语区/以「Safe Rusѕіа」为名义的移动端用户（原档案未披露具体受害省市与感染量）
* **涉事软件与样本**：伪装应用名 `Safe Rusѕіа`（含西里尔同形字符 `ѕ`/`і`）、安装包文件名 `Safe_Russia.apk`（体积 `6,750,966` 字节）、包名 `com.uisy.cache.installertest`、`minSdk=24` / `targetSdk=36`、签名文件 `META-INF/BPONI_AP.RSA`、恶意家族 `CraxsRAT`、高危权限 `android.permission.REQUEST_INSTALL_PACKAGES`（共声明 2 项权限，静态未声明无障碍服务）、核心组件 `MainActivity` 与 `MyVpnService`、SHA-256 `5f94e59c132a7ed0e35b60146d973a728ab9f390c8291f9547cee26c56427738`（本地总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/CraxsRAT_5f94e59c132a_5f94e59c132a7ed0e35b60146d973a728ab9f390c8291f9547cee26c56427738.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/CraxsRAT_5f94e59c132a7ed0.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装安全软件名称与品牌诱饵接触

* **行为序列与强迫交互**：
  1. 攻击者将样本打包为 `Safe_Russia.apk`，在应用名称中使用西里尔同形字符拼写为 `Safe Rusѕіа`，借用安全防护工具名义吸引目标用户下载侧载。
  2. 包名采用看似系统缓存与安装器测试的 `com.uisy.cache.installertest`，与所宣称的 `Safe Rusѕіа` 安全工具身份不符，且未内置 WebView 页面资产。
* **真实诱骗原话 / 界面文案**：原文未披露本样本自身启动页或弹窗的具体明文诱骗原话（该 APK 存在强加密标记，静态分析未提取到明文诱骗文案字符串；仅可见伪装应用名「Safe Rusѕіа」）。

![阶段 1 实景（同序列机制参照 · 真实真机 UTG 参照）：8 步真机 UTG 流转参照，展示伪造安全扫描/设备告警页显示 RISKY / IN DANGER 风险提示并诱导点击底部 GRANT / ENABLE NOW 前往高危权限设置](../../../../assets/samples/android/282a4dcdc285_utg_storyboard.png)

#### 阶段 2：诱导放行「允许安装未知应用」以投递二阶段载荷

* **行为序列与强迫交互**：
  1. 该一阶段样本仅静态显露 `android.permission.REQUEST_INSTALL_PACKAGES` 权限与主入口 `com.uisy.cache.installertest.MainActivity`。
  2. 样本运行后以安全更新、功能启用或服务配置为由，引导用户进入 Android 系统「允许安装未知应用」授权确认页面，手动放行未知来源安装权限，从而释放并安装二阶段 `CraxsRAT` 核心远控载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本样本运行期具体提示原话（因包内强加密导致字符串静态不可读）。

![阶段 2 实景（同序列机制参照 · 真实真机 UTG 参照）：多帧展示 Android 系统拦截未知来源安装弹窗与「Install unknown apps / Allow from this source」开关确认页，一阶段释放器借此诱导用户放行未知应用安装权限](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 3：隐蔽组件驻留与加密载荷衔接

* **行为序列与强迫交互**：
  1. 样本在组件拓扑中声明了 `com.uisy.cache.installertest.update.MyVpnService`，以系统更新或 VPN 通道组件命名掩护后台驻留行为。
  2. 原包自身静态未注册 `AccessibilityService` 与无障碍 XML 配置文件，亦未提取到明文外部 C2 URL 或 TRC-20 地址，其核心远控与窃密逻辑依赖加密组件或二阶段释放后的后续加载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **ZIP 强加密对抗**：本地落盘 APK 共包含 `107` 个条目，其中含 `1` 个 `classes.dex` 与 `4` 个 `androidx` `graphics-path` 原生库，但 ZIP 条目设置了强加密标记（`flag bit 6`），导致 `AndroidManifest.xml` 与 DEX 字节码无法直接静态展开解析。
* **签名与静态提取边界**：
  * 签名证书文件：`META-INF/BPONI_AP.RSA`。
  * 包结构元数据：`minSdk=24` / `targetSdk=36`、`Flutter libapp.so = False`、`UniApp = False`、内置 WebView 资产为 `False`。
  * 已提取组件与权限标识：权限 `android.permission.REQUEST_INSTALL_PACKAGES`；Activity `com.uisy.cache.installertest.MainActivity`；Service `com.uisy.cache.installertest.update.MyVpnService`；外联明文 URL 与 TRC-20 地址均未静态检出（可能加密或位于二阶段载荷/原生 SO 中）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（5f94e59c132a7ed0e35b60146d973a728ab9f390c8291f9547cee26c56427738）](https://bazaar.abuse.ch/sample/5f94e59c132a7ed0e35b60146d973a728ab9f390c8291f9547cee26c56427738)
* **真实下载样本**：
  * MalwareBazaar SHA-256：`5f94e59c132a7ed0e35b60146d973a728ab9f390c8291f9547cee26c56427738`
  * 本地归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/CraxsRAT_5f94e59c132a_5f94e59c132a7ed0e35b60146d973a728ab9f390c8291f9547cee26c56427738.zip`
  * 本地 APK 路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/CraxsRAT_5f94e59c132a7ed0.apk`
