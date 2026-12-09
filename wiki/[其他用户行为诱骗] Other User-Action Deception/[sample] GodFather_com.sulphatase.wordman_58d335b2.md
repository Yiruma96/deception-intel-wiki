# [sample] GodFather 伪装土耳其音乐下载器 `Müzik İndir` 分阶段投放内嵌无障碍木马案（`com.sulphatase.wordman` / `58d335b2`）

* **攻击类型**：其他用户行为诱骗 · 应用伪装双阶段投递器与无障碍木马（`GodFather` 家族）
* **活跃时间与地区**：2025 年 2 月 26 日（03:01:08 首次捕获于 MalwareBazaar） · 面向土耳其语移动端用户（应用显示名 `Müzik İndir`） · 单包体积 `4,857,283` 字节，内嵌 `4,134,252` 字节二阶段载荷 `assets/up.apk`（未披露具体感染规模与涉案金额）
* **涉事软件与样本**：
  * **恶意家族**：`GodFather`（MalwareBazaar 标签：`apk, GodFather, signed`）
  * **一阶段投递包**：`com.sulphatase.wordman`（桌面名 `Müzik İndir`，`minSdk=26` / `targetSdk=33`，签名证书 `META-INF/TUBERCUL.RSA`，仅声明 `android.permission.QUERY_ALL_PACKAGES` 与 `android.permission.REQUEST_INSTALL_PACKAGES`）
  * **内嵌二阶段载荷**：`assets/up.apk`（包名 `com.mulism.porched`，`application android:label=""` 空串；无障碍服务 `com.mulism.porched.rerelish`，声明 `BIND_ACCESSIBILITY_SERVICE`；WebView 组件 `com.mulism.porched.spiralvane`）
  * **完整 SHA-256**：`58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/GodFather_58d335b2fd86_58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/GodFather_58d335b2fd86126a.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装音乐下载工具投递与未知来源安装授权引导

* **行为序列与强迫交互**：
  1. 样本以土耳其语音乐工具 `Müzik İndir` 伪装诱导用户侧载一阶段包 `com.sulphatase.wordman`；外层仅申请 2 项权限且不声明无障碍服务与联网权限，以降低安装期风险感知。
  2. 冷启动进入主界面 `goldcrest`，界面仅提供单一交互按钮 `bowfin` 而无可见跳过入口；用户点击后若未具备安装权限，即跳转系统「安装未知应用」授权页（`ACTION_MANAGE_UNKNOWN_APP_SOURCES`），未授权时返回持续提示并循环停留在授权流程。
* **真实诱骗原话 / 界面文案**：

> **【应用桌面显示名称（`resources.arsc`）】**
> * `"Müzik İndir"`（土耳其语：“下载音乐”）

#### 阶段 2：不可取消弹窗强迫安装内嵌二阶段木马

* **行为序列与强迫交互**：
  1. 获取未知来源安装授权后，应用进入 `facecentered` 页面；每次恢复前台时检查二阶段包 `com.mulism.porched` 是否安装，若未安装则弹出不可取消（`setCancelable(false)`）且仅含单一正向确认按钮的 `AlertDialog`，形成阻断闭环。
  2. 用户点击唯一确认按钮后，应用通过 Android `PackageInstaller` Session 安装器释放并安装内嵌二阶段载体 `assets/up.apk`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段明文话术（弹窗标题、正文与确认按钮均指向加密字符串资源）。

#### 阶段 3：二阶段交接与隐身无障碍诱导边界

* **行为序列与强迫交互**：
  1. 二阶段应用 `com.mulism.porched` 安装完成后，一阶段组件 `nocuously` 写入本地状态标记并携带来源包名跳转拉起二阶段主进程。
  2. 二阶段 Manifest 将 `application android:label` 置空，使其无障碍服务 `com.mulism.porched.rerelish` 在系统无障碍服务列表中无法呈现可辨识名称，并借助 `spiralvane` 活动中的 `WebView` 加载解密后的远端诱导页面完成后续无障碍授权及窃密（远端页面文本与二阶段加密串未在静态层展开）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（二阶段引导文案经加密并由远端 `WebView` 加载）。

---

### 真实样本静态逆向与代码对抗特征

* **双阶段权限隔离架构**：一阶段 Manifest 仅包含 3 个混淆命名的 Activity（`goldcrest`、`facecentered`、`nocuously`），无 `Service`、无 `INTERNET`、无 `BIND_ACCESSIBILITY_SERVICE` 及 `SYSTEM_ALERT_WINDOW`，也无自带 HTML 覆盖层资产；完整 APK 与单 `classes.dex`（约 `877,700` 字节）间约 `3.9 MB` 的体积差全部来自内嵌载荷 `assets/up.apk`（`4,134,252` 字节）。
* **字符串对称加密与证书别名混淆**：一、二阶段分别通过独立加密类（`selfdistrust.graft` 与 `euphonium.pointlaced`）对开关名、目标包名、跳转动作及 Toast/弹窗提示串实施 AES/CBC 加密存储，致使纯静态明文字符串检索无命中；签名文件采用混淆别名 `META-INF/TUBERCUL.RSA`。
* **动态边界说明**：一阶段投放流转已在静态层完整还原；二阶段 `rerelish` 的实际运行期诱骗 UI、覆盖层呈现及后续窃密通信需在联网动态沙箱中观测确认。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（58d335b2fd86）](https://bazaar.abuse.ch/sample/58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3/)
* **真实下载样本**：
  * **完整 SHA-256**：`58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/GodFather_58d335b2fd86_58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/GodFather_58d335b2fd86126a.apk`
  * **关联归档与 UTG 目录**：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\58d335b2fd86126a\58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3.apk`；`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3.zip`（归档密码 `infected`）；真机 UTG 审计目录 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\GodFather__58d335b2fd`
