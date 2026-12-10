# [sample] BankBot 仿冒土耳其语「Sistem Güncelleştirmesi（系统更新）」加密 Repack 载荷诱开无障碍案

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用、伪造系统更新组件同名伪装、空壳混淆 DEX 误导层、加密 Repack 二阶段载荷、拒权叠加居中 Toast 与电池白名单索取
* **活跃时间与地区**：2024 年（归档于 `MalwareBazaar_2022_2026` 样本池） · 土耳其（应用名与无障碍服务名采用土耳其语 `"Sistem Güncelleştirmesi"`，真机运行界面叠加英文系统警告与居中 Toast） · 加密二阶段 Repack APK，整体体积 `5,544,315` 字节（表层误导 `classes.dex` 体积 `983,924` 字节）
* **涉事软件与样本**：
  * **伪装应用名 / 包名**：`Sistem Güncelleştirmesi`（土耳其语“系统更新”，仿冒 Android 系统更新组件） / `com.jiuloisetp.muvhbmbajhun`
  * **伪装无障碍服务名 / 服务类**：`Sistem Güncelleştirmesi` / `com.jiuloisetp.muvhbmbajhun.LaEInNhOgzA`（配置资源 `res/xml/gyuxrhtyavno.xml`，声明 `canRetrieveWindowContent="true"`、`typeWindowContentChanged|typeWindowStateChanged`、`flagReportViewIds`、`isAccessibilityTool="false"`，全局通配监听，未配置 `android:description`，且 `android:settingsActivity` 指向不存在的模板类 `com.example.root.myapplication.MainActivity`）
  * **恶意家族**：`BankBot`
  * **声明高危权限（Manifest 实测声明 22 项权限）**：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`RECORD_AUDIO`
  * **样本 SHA-256**：`038000aa704b98f988e032d47a151524d4bbf47a63a0129d3f984711d5497e0e`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BankBot_038000aa704b98f9.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒「系统更新」冷启动入口触发加密 Repack 二阶段载荷解密

* **行为序列与强迫交互**：
  1. 样本将桌面应用名设为 `"Sistem Güncelleştirmesi"`（系统更新），诱导用户以更新系统组件为由安装。用户点击桌面图标后启动 `MAIN/LAUNCHER` 入口 `com.jiuloisetp.muvhbmbajhun.kmomlakuour.hPdKACvDL`。
  2. 系统在进程启动时先加载 Manifest 中声明的 `Application` 入口 `com.gtdksnlp.lmensid.fTSeSCeN`，其 `onCreate` 调用 `NyMcNYDR.EPzxEa(Application)` 与 `NyMcNYDR.VzIsqYICcyG()`，在运行期对 `unknown/repack/` 目录下的 48 个无文件头魔数加密二进制 blob（`19B` 至 `254KB`）以及 `graphics.rpk` / `strings.rpk` 索引进行解密并动态还原真正引导逻辑与隐蔽马甲页面。
  3. 为隐藏多阶段界面跳转，Manifest 中还部署了十余个 `kmomlakuour.*` 马甲 `Activity`，全部配置 `android:label=""`、自定义图标 `@drawable/afsxrting`、`excludeFromRecents="true"` 及 `singleTask`，并在其余 `Activity` 使用随机串标签掩盖用途。
* **真实诱骗原话 / 界面文案**：

> **【桌面伪装应用与无障碍组件名称（`AndroidManifest.xml`）】**
> * 桌面应用与无障碍服务名称：`"Sistem Güncelleştirmesi"`（“系统更新”）

#### 阶段 2：加密载荷拉起系统无障碍设置页与零用途说明的同名条目

* **行为序列与强迫交互**：
  1. 加密二阶段载荷在运行期接管控制权后，将用户直接导向系统 `Accessibility`（无障碍）设置列表。
  2. 在 `DOWNLOADED APPS` 列表中，恶意外壳以经典蓝底白字 Android 机器人图标搭配 `"Sistem Güncelleştirmesi"`（`Off`）呈现，刻意与真实系统更新服务同名混淆。
  3. 用户点入 `"Sistem Güncelleştirmesi"` 详情页后，界面显示 `"Use Sistem Güncelleştirmesi"` 与 `"Sistem Güncelleştirmesi shortcut (Hold volume keys)"`；由于 `res/xml/gyuxrhtyavno.xml` 未配置 `android:description`，说明区显示 `"No description provided."`，用户完全无法看到该服务具备读取全部界面内容与控件 ID 的高危权限说明。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表与详情页显示文案（真机 UTG 实采）】**
> * 无障碍服务条目名：`"Sistem Güncelleştirmesi"`（“系统更新”）
> * 详情页开关与说明：`"Use Sistem Güncelleştirmesi"` / `"No description provided."`（未提供任何描述）

![阶段 2 实景（本机实拍）：SHA-256 前缀 038000aa704b 样本真机系统无障碍设置页实采画面，DOWNLOADED APPS 列表内显示伪装为 Android 机器人图标的 Sistem Güncelleştirmesi（Off）条目](../../../../assets/samples/android/038000aa704b_raw_frame.png)

#### 阶段 3：完全控制设备系统警告与拒权后电池白名单加居中 Toast 跨窗催权

* **行为序列与强迫交互**：
  1. 当用户在服务详情页拨动开启开关时，系统弹出高风险权限警告框 `"Allow Sistem Güncelleştirmesi to have full control of your device?"`，明示该服务可读取屏幕上全部内容、覆盖其他应用并跟踪交互、代用户执行操作（`Allow` / `Deny`）。
  2. 在真机 UTG 实测中，用户点击 `Deny` 拒绝授权后，样本并不崩溃退出，而是在 2.0 秒后自动转为弹出电池优化白名单请求框 `"Let app always run in background?"`（`Allowing Sistem Güncelleştirmesi to always run in the background may reduce battery life.`），诱导授予后台常驻权。
  3. 在拒绝 10.5 秒后的观测帧中，页面上方的白色电池优化对话框中央赫然叠加弹出居中 Toast `"Enable access for 'Sistem Güncelleştirmesi'"`，以跨窗提示持续催促用户返回开启无障碍权限，保持静默等待而不主动退出（`GRACEFUL_STAY_OR_DEGRADE`）。
* **真实诱骗原话 / 界面文案**：

> **【无障碍警告、电池白名单弹窗与跨窗居中 Toast（真机 UTG 实采）】**
> * 无障碍高风险确认框：`"Allow Sistem Güncelleştirmesi to have full control of your device? / Full control is appropriate for apps that help you with accessibility needs, but not for most apps. / View and control screen / View and perform actions"`（“允许 Sistem Güncelleştirmesi 完全控制您的设备吗？完全控制权限适用于帮助您满足无障碍需求的应用，但不适用于大多数应用。查看和控制屏幕 / 查看和执行操作”）
> * 电池优化白名单弹窗：`"Let app always run in background? / Allowing Sistem Güncelleştirmesi to always run in the background may reduce battery life."`（“允许应用始终在后台运行吗？允许 Sistem Güncelleştirmesi 始终在后台运行可能会缩短电池续航时间。”）
> * 叠加居中 Toast：`"Enable access for 'Sistem Güncelleştirmesi'"`（“为 ‘Sistem Güncelleştirmesi’ 启用访问权限”）

![阶段 3 实景（本机实拍）：SHA-256 前缀 038000aa704b 样本 7 帧真机 UTG 流转图，展示系统无障碍列表中 Sistem Güncelleştirmesi 条目、无说明详情页（No description provided.）、完全控制设备系统警告框（Deny），以及拒权后弹出后台常驻白名单弹窗（Let app always run in background?）并叠加居中 Toast 提示](../../../../assets/samples/android/038000aa704b_utg_storyboard.png)

#### 阶段 4：无障碍窗口内容监听、广播保活与银行凭证窃密

* **行为序列与强迫交互**：
  1. 一旦受害者开启 `"Sistem Güncelleştirmesi"` 无障碍服务，`LaEInNhOgzA` 即绑定并监听 `typeWindowContentChanged | typeWindowStateChanged` 事件，依托 `canRetrieveWindowContent="true"` 与 `flagReportViewIds` 实时读取前景银行与支付应用界面元素。
  2. 配合声明的 `SYSTEM_ALERT_WINDOW` 悬浮窗权限、`PACKAGE_USAGE_STATS`、全套短信收发权限（`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`）以及高优先级广播接收器 `ixqsuxinj.BEAfZdraNzrV`（`priority=999`，监听 `BOOT_COMPLETED`、`USER_PRESENT`、`SCREEN_ON`、`CONNECTIVITY_CHANGE`），木马可持续在后台保持驻留、弹出覆盖页面并窃取银行凭据与短信验证码。
* **真实诱骗原话 / 界面文案**：原文未披露加密 Repack 载荷内部具体覆盖层或窃密页面的图文话术。

---

### 真实样本静态逆向与代码对抗特征

* **误导性占位 DEX 与加密 `repack` 载荷分离**：
  * 样本整体体积 `5,544,315` 字节，表层 `classes.dex`（`983,924` 字节）虽无商用加壳特征，但完全作为字节码级误导层：Manifest 中声明的全部实际业务类（如 `LaEInNhOgzA`、`kmomlakuour.hPdKACvDL`）在该 DEX 中均不存在；DEX 内实际填充 416 个 `com.gtdksnlp.lmensid.*` 混淆类，充斥 `if (true != this.LZxciwKEI)`、`switch(156458)` 死分支及插字乱序占位字符串（如 `"epetsn csiuhiftg asrbpamaoc..."`），静态检索 `ACCESSIBILITY_SETTINGS`、`DexClassLoader`、`getAssets`、`Cipher`、`GLOBAL_ACTION_BACK` 均零命中。
  * 真实业务代码与界面资源全部封存于 `unknown/repack/` 目录下 48 个无文件头魔数的加密二进制 blob（`19B` 至 `254KB`），并通过 `unknown/repack/strings.rpk`（内含索引路径 `repack/graphics.rpk`）与 `graphics.rpk` 在运行期解密释放。
* **跨家族复用模板指纹与隐藏设置**：
  * `res/xml/gyuxrhtyavno.xml` 中的 `android:settingsActivity` 硬编码指向本应用根本不存在的示例模板类 `com.example.root.myapplication.MainActivity`，该残留指纹与同年代多家族暗网打包器样本高度一致；同时 `res/xml/gyuxrhtyavno.xml` 刻意省去 `android:description` 以隐藏权限用途。
  * `AndroidManifest.xml` 实测声明 22 项权限，明文命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无对应单一公开事件报告链接（本档案为 `MalwareBazaar_2022_2026` 样本池在野实样静态逆向与真机 UTG 实采分析；关联主线事件：`[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据.md`）
* **真实下载样本**：
  * 样本归属：`MalwareBazaar_2022_2026` 样本池
  * 样本 SHA-256：`038000aa704b98f988e032d47a151524d4bbf47a63a0129d3f984711d5497e0e`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BankBot_038000aa704b98f9.apk`
