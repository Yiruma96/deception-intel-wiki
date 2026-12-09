# [sample] Vultur 伪装 McAfee Security 极简原生层一阶段安装释放器样本剖析（com.newpack.test1.baltex / ef04b246）

* **攻击类型**：高危权限诱导 · 假冒杀毒软件品牌（`McAfee Security`）零无障碍一阶段安装器/释放器（借 `REQUEST_INSTALL_PACKAGES` 与原生库隐藏投递链路）
* **活跃时间与地区**：MalwareBazaar 首次捕获于 2024-07-09 07:45:44 · 具体活跃地区与感染规模未在单包档案中披露
* **涉事软件与样本**：恶意家族 `Vultur`（一阶段 Dropper 雏形） · 伪装应用名 `McAfee Security` · 原始样本文件名 `McAfee_Security.apk`（包名 `com.newpack.test1.baltex`，体积 `4,095,458` 字节，标签 `apk, vultur`，`minSdk=26` / `targetSdk=33`） · 组件 `MainActivity`、`CrashActivity` · 关键权限 `REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`（共 5 项清单权限，无无障碍服务） · 原生库 `libnative-lib.so`（四架构） · 关联母事件 `Vultur假McAfee与Xenomorph与Mandrake高危无障碍木马` · SHA-256 `ef04b246dc6c3ba619994cdbbaf010833d7164ef98d3ef04696223a132b793da` · 本地样本总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Vultur_ef04b246dc6c_ef04b246dc6c3ba619994cdbbaf010833d7164ef98d3ef04696223a132b793da.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Vultur_ef04b246dc6c3ba6.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假冒知名杀毒品牌 McAfee Security 伪装装机

* **行为序列与强迫交互**：
  1. 样本图标与名称均仿冒知名安全厂商产品 `McAfee Security`（包名使用测试特征明显的 `com.newpack.test1.baltex`），仅在清单中声明 5 项权限，刻意不注册 `AccessibilityService` 或 `BIND_ACCESSIBILITY_SERVICE`，规避安装前期的静态高敏权限审计。
  2. 应用入口仅暴露 `MainActivity` 与 `CrashActivity`，表面交互结构极其精简，实际逻辑及外联配置下沉至原生共享库 `libnative-lib.so` 执行。
* **真实诱骗原话 / 界面文案**：原文未披露本样本具体前置UI或扫描弹窗的逐字话术；静态字符串提取命中诱骗相关关键词 `install`、`security`（以及 `login` 字符串）。

![阶段 1 实景（本机实拍参照 · 同序列安全扫描告警诱导流转）：假冒杀毒软件展示扫描风险状态并引导点击授权或立即启用按钮](../../../../assets/samples/android/282a4dcdc285_utg_storyboard.png)

#### 阶段 2：借包枚举与未知来源安装权限投递后续载荷

* **行为序列与强迫交互**：
  1. 样本声明 `QUERY_ALL_PACKAGES` 枚举设备已安装应用环境，并利用 `REQUEST_INSTALL_PACKAGES` 在运行时发起后续恶意 APK 安装请求。
  2. 系统弹出未知来源安装限制提示后，诱导用户前往系统“安装未知应用（Install unknown apps）”设置页开启 `Allow from this source`，随后确认安装二阶段载荷（在同族 Vultur 攻击流中用于进一步释放无障碍与 VNC 控屏载荷；本包自身静态层仅呈现先装包后投递的加载器形态）。
* **真实诱骗原话 / 界面文案**：原文未披露本样本安装引导页面的具体自绘话术。

![阶段 2 实景（本机实拍参照 · 同序列未知来源安装拆盾与投递流转）：系统拦截后引导前往 Install unknown apps 开启 Allow from this source 并确认安装内嵌/下发 APK](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **极简 DEX + 四架构原生库结构**：
  * APK 总体积 `4,095,458` 字节，但主 **DEX 文件仅 `24,164` 字节**（无商用加壳命中）。
  * 核心加载与解密/释放逻辑隐藏在随包打包的 **四架构原生共享库 `libnative-lib.so`** 中，静态层面无法在 DEX 明文提取到任何硬编码 C2 或外联 URL（`urls` 数组为空）。
* **Manifest 权限与组件特征**：
  * `AndroidManifest.xml` 共声明 **5 项权限**，高敏项集中于 `android.permission.REQUEST_INSTALL_PACKAGES` 与 `android.permission.QUERY_ALL_PACKAGES`。
  * 清单级无障碍服务与无障碍绑定权限均为零（`BIND_ACCESSIBILITY_SERVICE` 未声明，无障碍 XML 配置为 `无`）。
  * 仅包含 2 个核心 Activity：`com.newpack.test1.baltex.MainActivity`、`com.newpack.test1.baltex.CrashActivity`，无后台常驻 Service 声明。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（ef04b246dc6c3ba619994cdbbaf010833d7164ef98d3ef04696223a132b793da）](https://bazaar.abuse.ch/sample/ef04b246dc6c3ba619994cdbbaf010833d7164ef98d3ef04696223a132b793da/)
* **真实下载样本**：
  * MalwareBazaar：`https://bazaar.abuse.ch/sample/ef04b246dc6c3ba619994cdbbaf010833d7164ef98d3ef04696223a132b793da/`
  * SHA-256：`ef04b246dc6c3ba619994cdbbaf010833d7164ef98d3ef04696223a132b793da`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Vultur_ef04b246dc6c_ef04b246dc6c3ba619994cdbbaf010833d7164ef98d3ef04696223a132b793da.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Vultur_ef04b246dc6c3ba6.apk`
