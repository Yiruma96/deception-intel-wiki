# [sample] LeifAccess 伪装系统安全服务加密字符串并借 CSS 伪装文件动态加载无障碍恶意载荷（6032c1a8）

* **攻击类型**：高危权限诱导 · Android `LeifAccess` 家族仿冒系统安全服务结合 `.css` 伪装动态 DEX 加载与 `Settings$Secure` 轮询逼开无障碍服务
* **活跃时间与地区**：捕获年份 `2020` · Android 平台（样本 APK 体积 307,935 字节）
* **涉事软件与样本**：伪装应用 `SystemSecurityServices`（无障碍列表服务名同步伪装为 `SystemSecurityServices`，包名 `com.services.ibgpe.hflbsqqjrmlfej`）；恶意家族 `LeifAccess`；混淆与内嵌组件 `com.inter.obfuscated.a~z`、`assets/fields.css`（二阶段 DEX 伪装文件）、`guide.gif`（引导图）、观测跳转组件 `com.axl.mngp.dibd` / `com.axl.mngp.lwwny` / `com.services.AccService`；高危权限 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW` 等（Manifest 共 9 项权限）；样本 SHA-256 `6032c1a8b54f3daf9697a49fdd398d3ebe35f3fec3d945d6d8e9588043332969`（本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/LeifAccess_6032c1a8b54f3daf.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：系统安全服务身份仿冒与无界面入口分发

* **行为序列与强迫交互**：
  1. 恶意 APK 将 `application` 与无障碍 `service` 均命名为 `SystemSecurityServices`，伪装为系统级安全/防病毒核心组件。
  2. 真机 UTG 动态实测显示，样本启动后先经过系统权限复核界面（`ReviewPermissionsAct`，申请文件媒体、电话与联系人权限），点击 `Continue` 后进入载体 Activity `dibd`（在较新版本 Android 真机上会因目标 SDK 较旧触发系统兼容告警提示框，关闭后停留在空白载体页面并尝试跳转 `com.axl.mngp.lwwny` 与 `com.services.AccService`）。
  3. 在设计逻辑上，入口 Activity 不直接展示业务界面，而是作为无界面反射分发器承载加密加载流程。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 以 `SystemSecurityServices` 名义及「保护手机免受病毒」类防病毒安全防护文案为诱饵，配合内置 `guide.gif` 动图步骤教导用户打开无障碍开关。

![阶段 1 实景（本机实拍）：LeifAccess（6032c1a8b54f）真机 UTG 实测画面，展示伪装名「SystemSecurityServices」的系统权限复核页、旧版 Android 兼容警告弹窗及空白载体跳转状态](../../../../assets/samples/android/6032c1a8b54f_utg_storyboard.png)

#### 阶段 2：Base64 + 16 轮 XOR 解密与伪装 `.css` 动态装载二阶段 DEX

* **行为序列与强迫交互**：
  1. 样本对所有关键字符串（Action、目标类名、方法名、日志与诱导文案）采用 Base64 编码叠加 16 轮循环 XOR 加密，并在代码层将业务类混淆为 `com.inter.obfuscated.a~z`。
  2. 二阶段核心恶意 DEX 被刻意伪装成前端样式表文件存放于 `assets/fields.css`，由 `DexClassLoader` 在运行期动态解密并反射加载，规避常规代码扫描对资源目录可执行载荷的排查。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：`Settings$Secure` 轮询强跳无障碍设置与自动控制

* **行为序列与强迫交互**：
  1. 加载二阶段载荷后，恶意界面结合不可取消引导窗与 `guide.gif` 图文指引用户跳转至系统「无障碍」设置页开启 `SystemSecurityServices`。
  2. 后台持续轮询系统 `Settings$Secure` 读取当前已启用的无障碍服务状态；只要未检测到授权成功，便反复强制重新拉起系统无障碍设置页，形成拒权强迫闭环。
  3. 用户一旦确认授权「允许完全控制设备」，恶意模块即可利用无障碍能力执行自动点击、手势模拟及自动化文本填充。
* **真实诱骗原话 / 界面文案**：原文未披露更多逐字引导文本。

![阶段 3 实景（系统机制参照）：Android 系统「Accessibility」设置列表及「Allow ... to have full control of your device?」系统终态授权确认弹窗真实流转参照](../../../../assets/samples/android/69f1433daddd_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **APK 与 Manifest 静态锚点**：
  * 未加壳标准 APK（307,935 字节），内置 1 个未加壳 DEX（11,444 字节，`packer_hits` 为空）；`AndroidManifest.xml` 声明 9 项权限，直接命中 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW` 与 `AccessibilityService` 组件定义。
* **多层混淆与资产伪装手法**：
  * **双层字符串加密**：关键 Action、类名、方法名与引导文本均经 `Base64 + 16 轮循环 XOR` 加密处理，避免明文敏感字符串直接暴露。
  * **非代码资产伪装 DEX**：将二阶段可执行 DEX 伪装为 `assets/fields.css` 样式文件，运行期调用 `DexClassLoader` 装载执行。
  * **类名与入口隐匿**：类名混淆为 `com.inter.obfuscated.a~z`，入口 Activity 无可见 UI 仅作反射分发，且 `application` 与 `service` 复用同一 `SystemSecurityServices` 伪装身份标识。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无外部网页报告链接（本档案依据本地归档实样逆向与真机 UTG 实测整理）。
* **真实下载样本**：
  * SHA-256：`6032c1a8b54f3daf9697a49fdd398d3ebe35f3fec3d945d6d8e9588043332969`
  * 本地 APK 载荷路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/LeifAccess_6032c1a8b54f3daf.apk`
