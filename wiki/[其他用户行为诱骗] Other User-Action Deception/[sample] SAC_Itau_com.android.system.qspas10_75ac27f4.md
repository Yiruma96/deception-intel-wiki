# [sample] SAC_Itau_com.android.system.qspas10_75ac27f4（巴西 Itaú 银行仿冒系统优化投放器：假 Google Play Protect 徽章串联 VPN 与未知来源 Session 静默安装案）

* **攻击类型**：其他用户行为诱骗（假系统优化与侧载投放器） · 冒充银行客服（S.A.C ITAÚ）与系统优化工具，借 `VpnService` 授权与未知来源安装阻断循环，通过 `PackageInstaller.Session` 静默解密安装加密二阶段无障碍恶意载荷并自毁清痕
* **活跃时间与地区**：2026 年（MalwareBazaar 捕获） · 巴西（面向巴西 Itaú 银行用户，界面主体采用巴西葡萄牙语，并内置德/西/法/意/英多语“开启未知来源安装”提示分支） · 样本文件大小 `6,328,682` 字节；原始单包档案未披露具体受害人数与涉案金额
* **涉事软件与样本**：
  * **伪装应用**：`S.A.C ITAÚ`（包名 `com.android.system.qspas10`，冒用 `android.system` 系统命名空间；单一 `LAUNCHER` Activity `com.android.system.qspas10.MainActivity`，`singleTop`）
  * **关联恶意家族与事件**：`Brazil_Itau_2026`（关联 2026 巴西 Itaú 企业银行与 S.A.C 优化页诱开无障碍窃密链路）
  * **核心组件与加密载荷**：单 `classes.dex`（`450,696` 字节，未加壳，APK 共 `99` 个条目）；常量字符串经 `e0.a`（Base64 + XOR）加密；加密二阶段 APK 载荷 `assets/dbliqgnjl.dat`（LCG-XOR 流加密）；核心组件包括 `MainActivity`、`VpnKillService` 与广播接收器 `RcvJbrzn`
  * **高危权限与能力**：Manifest 共声明 `8` 项权限，包含 `REQUEST_INSTALL_PACKAGES` 与 `BIND_VPN_SERVICE`；一阶段自身不声明 `BIND_ACCESSIBILITY_SERVICE`，无本地 HTML 资产或明文外联 URL，真正的无障碍服务、服务名称、描述文本与叠加窃密界面均封装于加密二阶段载荷 `assets/dbliqgnjl.dat` 中
  * **SHA-256**：`75ac27f46332584b7c8ded625e75c6a019d7d90575f622922596ec0590db92ea`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Brazil_Itau_2026_75ac27f46332584b.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：极简权限投递与冷启动“系统优化 + Play Protect 验证”假页锁死

* **行为序列与强迫交互**：
  1. 样本以巴西 Itaú 银行客服名义（桌面显示名 `S.A.C ITAÚ`）与系统包名格式 `com.android.system.qspas10` 进行侧载投递。为绕过静态多权限阈值检测与无障碍特征扫描，一阶段 APK 的 Manifest 仅声明 `REQUEST_INSTALL_PACKAGES`、`BIND_VPN_SERVICE` 等 `8` 项权限，完全不注册无障碍服务。
  2. 受害者点击桌面图标冷启动后，`MainActivity.onCreate()` 调用 `J()` 以纯代码构建全屏白底 `LinearLayout` 假系统优化界面，顶部显示 `S.A.C ITAÚ` 与 Google 绿（`#01875F`）副标题 `Aguarde o procedimento...`，中部展示水平进度条与 `Otimizando sistema` 卡片，底部印有伪造安全背书 `✓ Google Play Protect verificado`。
  3. 界面构建时将所有按钮与辅助可选文本控件均设为 `setVisibility(8)`（隐藏），不提供任何取消、跳过或退出按钮，用户在端内无任何可点击出口，只能被推进至后续系统授权流程。
* **真实诱骗原话 / 界面文案**：

> **【冷启动假系统优化与 Play Protect 伪造背书界面（`MainActivity.J` / `strings.xml`）】**
> * 应用标题：`"S.A.C ITAÚ"`
> * 副标题：`"Aguarde o procedimento..."`（葡萄牙语：“请稍候，正在处理...”）
> * 卡片标题：`"Otimizando sistema"`（葡萄牙语：“正在优化系统”）
> * 底部伪造安全徽标：`"✓ Google Play Protect verificado"`（葡萄牙语：“✓ 已通过 Google Play 保护机制验证”）

#### 阶段 2：串联 VPN 授权与“安装未知应用”受限设置拒权死循环

* **行为序列与强迫交互**：
  1. `MainActivity.onCreate()` 随即调用 `l()` 触发强迫授权门闸：首先检查 `VpnService.prepare(this)`，若返回非空则以 `requestCode=9999` 弹出系统 VPN 连接授权对话框；随后检查 `canRequestPackageInstalls()`，若尚未放行未知来源安装，则在卡片正文填入 `MainActivity.k()` 根据系统语言返回的引导文案，并强跳系统“安装未知应用”设置页。
  2. 真机 UTG 复现（`8` 节点 / `12` 边）显示，若受害者拒绝授权或从系统设置页直接返回，`MainActivity.onActivityResult()` 会在 `150ms` 延时后再次调用 `l()`，`onResume()` 亦立即调用 `l()`，重新拉起未完成授权的系统界面（`onCreate` 的重试分支同时显示 `"Retrying..."`），构成无限重跳循环，直至 VPN 授权与未知来源安装两项权限全部授予。
* **真实诱骗原话 / 界面文案**：

> **【受限安装引导与状态切换文案（`MainActivity.k` / `MainActivity.onCreate`）】**
> * 葡萄牙语主分支：`"Para continuar, ative a permissão de instalação de fontes desconhecidas nas configurações."`（“要继续，请在设置中开启从未知来源安装的权限。”）
> * 英文默认分支：`"To continue, enable installation from unknown sources in settings."`（“要继续，请在设置中开启从未知来源安装。”）
> * 重试状态提示：`"Retrying..."`（英语：“正在重试...”）

#### 阶段 3：LCG-XOR 密文解密与 `PackageInstaller.Session` 静默投递二阶段载荷

* **行为序列与强迫交互**：
  1. 当 `VpnService.prepare(this)` 返回 `null` 且 `canRequestPackageInstalls()` 为 `true` 时，`MainActivity` 将卡片正文切换为 `"Installing..."`，并启动后台线程 `j` 调用 `MainActivity.L()`。
  2. `L()` 从 `assets/dbliqgnjl.dat` 读取加密的二阶段 APK，使用线性同余流密码（LCG-XOR）实时解密，随后通过反射调用 `PackageInstaller.createSession` / `openSession` / `commit`（显式置位 `INSTALL_ALLOW_DOWNGRADE` 等安装标志）在后台静默写入并提交安装会话，由 `PendingIntent` 回调指向广播接收器 `RcvJbrzn`；若安装失败则每 `3–5` 秒循环重试。
* **真实诱骗原话 / 界面文案**：

> **【静默安装阶段界面状态文案（`MainActivity.l` / `MainActivity.L`）】**
> * 安装状态提示：`"Installing..."`（英语：“正在安装...”）

#### 阶段 4：拉起二阶段载荷、直跳无障碍设置与一阶段自毁清痕

* **行为序列与强迫交互**：
  1. `PackageInstaller` 会话提交成功触发 `RcvJbrzn.onReceive()`（`STATUS_PACKAGE_INSTALLED`），经 `e()` 与线程 `t` 调用 `RcvJbrzn.d()`。
  2. `RcvJbrzn.d()` 最多循环 `4` 次（间隔 `800ms / 1200ms / 1800ms`）尝试通过 `getLaunchIntentForPackage`（回退至 `<pkg>.A1`）拉起二阶段载荷，随后无条件调用 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))`（附带 `NEW_TASK | CLEAR_TASK` 标志）将受害者直接推入系统无障碍服务列表页，由二阶段载荷接管后续无障碍诱导与银行凭据窃密。
  3. 跳转完成或检测到目标载荷进程连续两次存活后，`RcvJbrzn.c()` 通过 `setComponentEnabledSetting(..., COMPONENT_ENABLED_STATE_DISABLED, 1)` 禁用 `MainActivity`、`VpnKillService` 与 `RcvJbrzn`，延时 `300ms` 后执行 `Process.killProcess(myPid())` 抹除一阶段图标与运行痕迹，增加受害者事后回溯阻断来源的难度。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（一阶段本包未声明 `AccessibilityService` 或注入无障碍说明文案，直接跳转系统无障碍设置列表，后续列表项名称与引导文本位于静态加密的二阶段载荷 `assets/dbliqgnjl.dat` 内）。

---

### 真实样本静态逆向与代码对抗特征

* **单权限投放器与极简结构**：
  * APK 共 `99` 个条目，单 `classes.dex`（`450,696` 字节），未加壳，Manifest 仅声明 `8` 项权限，核心敏感权限为 `REQUEST_INSTALL_PACKAGES` 与 `BIND_VPN_SERVICE`，无 `BIND_ACCESSIBILITY_SERVICE` 声明及本地 HTML/URL 资产，以“轻壳 + 加密内嵌载荷”规避静态多权限与无障碍组合规则。
* **无跳过纯代码 UI 与多语言诱导开关**：
  * `MainActivity.J()` 直接在 Java/Smali 层动态拼装界面，`setVisibility(8)` 隐藏全部辅助按钮与退出口；`MainActivity.k()` 硬编码 `pt/de/es/fr/it/en` 六语种未知来源开启指引，而 `"Installing..."` 与 `"Retrying..."` 硬编码为英文。
* **核心代码锚点与流解密 / 反射对抗机制**：
  * **常量与载荷加密**：字符串常量经 `e0.a`（Base64 + XOR）混淆；内嵌二阶段载荷位于 `assets/dbliqgnjl.dat`，在 `MainActivity.L()` 中以 LCG-XOR 流密码 `j = (j * 1664525 + 1013904223) & 0xFFFFFFFF`（取 `(j >> 24) & 0xFF`）解密。
  * **隐藏 API 绕过与 Session 静默安装**：`MainActivity.j()` 通过 `setHiddenApiExemptions(["L"])` 解除 Android 隐藏 API 限制；`MainActivity.L()` 反射操纵 `PackageInstaller.Session` 标志（`i3 | 6`，SDK ≥ 31 时置位 `4194310 | i3`）。
  * **自毁清痕与 VPN 辅助组件**：`VpnKillService` 声明为 VPN 服务并包含 `killInstantly` 反射调用；`RcvJbrzn.c()` 禁用 `MainActivity`、`VpnKillService`、`RcvJbrzn` 三大组件并自杀进程。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于 MalwareBazaar 捕获样本与本地静态逆向及真机 UTG 实测档案整理）。
* **真实下载样本**：
  * **SHA-256**：`75ac27f46332584b7c8ded625e75c6a019d7d90575f622922596ec0590db92ea`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Brazil_Itau_2026_75ac27f46332584b.apk`
  * **关联本地实样与真机 UTG 目录**：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Unattributed__75ac27f463.apk`；`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Unattributed__75ac27f463`
