# [sample] Cerberus 15 个连续空格隐身桌面名、4 个 NoDisplay 空活动与土耳其语命令式无障碍标签二阶段加密加载木马逆向分析（com.safe.census / a8ecd437）

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用（15 空格空白应用名隐身 + 4 个 `NoDisplay` 隐匿 Activity + `assets/UBFpLdj.json` 二阶段加密 DEX 动态注入 + 土耳其语命令式无障碍服务名 `'Lütfen izin Veriniz'` 诱导 + 设备管理器防卸载）
* **活跃时间与地区**：2024 年 · 土耳其等地区（无障碍服务标签采用土耳其语；归属事件参见同目录 `[事件] Cerberus 无障碍覆盖与短信拦截Android银行木马.md`）
* **涉事软件与样本**：伪装包名 `com.safe.census`（名义为人口普查相关工具，桌面应用名称由 15 个连续空格 `"               "` 构成实现无字隐身，`targetSdkVersion=30`） · 恶意家族 `Cerberus` · 无障碍服务类名 `com.vgvvqankgtozrwm.hjhpxppobbyze.ozjexsg.ijedaqwrajkyto`（服务列表标签为土耳其语 `"Lütfen izin Veriniz"`，配置文件 `res/xml/iwxj.xml` 刻意缺失 `android:description`，启用 `canRetrieveWindowContent="true"`、`flagIncludeNotImportantViews | flagReportViewIds`，`isAccessibilityTool="false"` 且未限定 `packageNames`） · 设备管理器接收器 `csebcib.wasktbfdhiqkhqa`（配置 `@xml/kxjblzewzbmdealq`） · 加密二阶段载荷 `assets/UBFpLdj.json`（`66 KB` 高熵二进制数据） · Manifest 声明 35 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`RECORD_AUDIO`、`CALL_PHONE`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS` 及 `<category android:name="android.app.role.SMS"/>` 默认短信角色） · 含 1 个未加壳加载器 DEX（`1,474,732` 字节，APK 总大小 `1,134,158` 字节）及 HTML/JS 资产 4 份 · SHA-256 `a8ecd437766e7960bf5002c553dc047f50db750818bee1a3f0ffdff1633f0d1b` · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_a8ecd437766e7960.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：15 空格桌面隐身与冷启动二阶段加密 DEX 反射注入

* **行为序列与强迫交互**：
  1. 样本在 `AndroidManifest.xml` 中将 `application` 的 `android:label` 设为 **15 个连续空格**（`"               "`），使应用图标在桌面与近期任务中不呈现任何可见文字名称；同时声明 `fyygvslonj`、`dpugiw`、`lvawixefqmeze`、`hkmetfanmljay` 等多个 `android:label=""` 的空标签 Activity，并叠加 `Theme.NoDisplay` 与 `excludeFromRecents` 隐藏界面踪迹。
  2. 进程冷启动时，一阶段加载器 `com.safe.census.RUnIiIeYsTrTmDeJoKxMkFpEbWxUd#attachBaseContext` 静默运行，依次调用 `anciententire()` / `sniffdeliver()`、`fortuneshare()`、`lectureprovide()` 与 `HNgFdCpWk.processrelief()`。
  3. 随后 `HNgFdCpWk.roughsubway()` 通过反射实例化 `AssetManager` 从 `assets/UBFpLdj.json` 读取 `66 KB` 高熵加密载荷并写入临时文件解密，再由 `PMrBlAwLpWbGsPjQlDhOjOzOmLdRyHaQxIeJkGfNsOcGh.chefuncover()` 反射改写 `LoadedApk` 的 `ClassLoader` 字段，将真正的二阶段恶意 DEX 动态注入进程内存。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段可见诱导文本（应用桌面名称为 15 个连续空格，一阶段加载器无界面文案且不附带 `strings.xml` 或常规布局 XML）。

#### 阶段 2：动态解密注入二阶段界面跳转系统无障碍设置

* **行为序列与强迫交互**：
  1. 真机动态 UTG 实测显示，由加密二阶段载荷控制的前台引导逻辑在启动后即通过 `WebView` 引导并拉起 Activity `dpugiw`，直接将受害者跳转至 Android 系统无障碍服务列表页（`Accessibility Service` → `DOWNLOADED SERVICES`），并在屏幕底部叠加悬浮引导指示图标与提示语，要求用户开启目标服务。
  2. 由于所有页面跳转与二阶段交互文案均封装在运行时解密的 `UBFpLdj.json` DEX 内（一阶段静态 DEX 中对 `AccessibilityService`、`ACTION_ACCESSIBILITY_SETTINGS` 与 `ACTION_APPLICATION_DETAILS_SETTINGS` 均无明文引用），该引导链仅在运行期解密后显露。
* **真实诱骗原话 / 界面文案**：

> **【真机动态实拍界面底部叠加引导提示（英文，对应 `dpugiw` 跳系统设置实采画面）】**
> * `"Enable 'Lütfen izin Veriniz'"`（直译：“启用‘请授予许可’”，配合底部居中右向箭头图标引导点击）

#### 阶段 3：系统无障碍列表呈现土耳其语命令式诱骗标签

* **行为序列与强迫交互**：
  1. 进入系统 `Accessibility Service` 的 `DOWNLOADED SERVICES` 列表后，用户看到的并非与包名 `com.safe.census` 相关的功能名，而是直接被命名为土耳其语命令式请求语 `"Lütfen izin Veriniz"`（意为“请授予许可”）的恶意服务条目。
  2. 同时，`res/xml/iwxj.xml` 刻意不声明 `android:description`，导致系统服务详情页不显示任何用途说明，用户无法获知该服务具备 `canRetrieveWindowContent="true"`、`flagIncludeNotImportantViews | flagReportViewIds` 且未设 `packageNames` 白名单的全屏读取能力。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表项名称（土耳其语，`AndroidManifest.xml:119-124` 与真机实采）】**
> * `"Lütfen izin Veriniz"`（直译：“请授予许可”）

![阶段 3 实景（本样本实采真机画面）：系统 `Accessibility Service` 的 `DOWNLOADED SERVICES` 列表展示 `Lütfen izin Veriniz`（OFF），底部叠加圆形右向箭头与 `"Enable 'Lütfen izin Veriniz'"` 引导提示](../../../../assets/samples/android/a8ecd437766e_utg_storyboard.png)

#### 阶段 4：全屏敏感窗口监听、设备管理器防卸载与银行盗刷能力面

* **行为序列与强迫交互**：
  1. 用户启用该无障碍服务后，由二阶段 DEX 中的 `com.vgvvqankgtozrwm.hjhpxppobbyze.ozjexsg.ijedaqwrajkyto` 接管全机窗口读取，配合 `SYSTEM_ALERT_WINDOW` 悬浮窗权限、`REQUEST_INSTALL_PACKAGES` 及短信收发/拦截权限（含 `android.app.role.SMS` 角色与 `SEND_SMS/READ_SMS/RECEIVE_SMS`），实施银行覆盖层钓鱼与双因素短信验证码截获。
  2. 一阶段清单同时预先注册 `BIND_DEVICE_ADMIN` 设备管理员接收器 `csebcib.wasktbfdhiqkhqa`（监听 `DEVICE_ADMIN_DISABLED` 事件），结合 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 与 `WRITE_SETTINGS` 阻止受害者禁用权限或卸载恶意样本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **两阶段反射注入加载器（`packed_or_encrypted`）**：
  * 一阶段 APK 仅包含 1 个加载器 DEX（`1,474,732` 字节，无商用加壳特征）与 4 份内嵌 HTML/JS 资产，APK 内不存在 `res/values*/strings.xml` 与常规布局 `layout` 文件，仅存 5 个 XML 文件（`attrs`、`ids`、`public`、`iwxj`、`kxjblzewzbmdealq`）。
  * 一阶段类名与方法名全量随机化（如 `RUnIiIeYsTrTmDeJoKxMkFpEbWxUd`、`HNgFdCpWk`、`PMrBlAwLpWbGsPjQlDhOjOzOmLdRyHaQxIeJkGfNsOcGh`）并插入大量无效算术与控制流混淆；核心注入链为 `attachBaseContext()` → `HNgFdCpWk.roughsubway()` 读取解密 `assets/UBFpLdj.json`（`66 KB`）→ `chefuncover()` 反射替换 `LoadedApk` 的 `ClassLoader`。
* **空白标签隐身与无障碍配置特征**：
  * `AndroidManifest.xml` 中 `application android:label` 为 15 个连续空格 `"               "`；4 个隐匿 Activity（`fyygvslonj`、`dpugiw`、`lvawixefqmeze`、`hkmetfanmljay`）均置 `label=""` 且配置 `Theme.NoDisplay` / `excludeFromRecents`。
  * 无障碍服务 `com.vgvvqankgtozrwm.hjhpxppobbyze.ozjexsg.ijedaqwrajkyto`（`AndroidManifest.xml:119-124`）声明 `android:label="Lütfen izin Veriniz"`，配置 `res/xml/iwxj.xml` 启用 `canRetrieveWindowContent="true"`、`flagIncludeNotImportantViews | flagReportViewIds`，刻意缺失 `android:description` 且不限制 `android:packageNames`。
* **高危权限与设备管理器锚点**：
  * `AndroidManifest.xml` 声明 35 项权限，明文命中 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`；设备管理器接收器为 `csebcib.wasktbfdhiqkhqa`（`@xml/kxjblzewzbmdealq`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立网页报告（本篇为基于本地实样静态逆向与真机动态 UTG 复现的单包实证档案；归属事件参见同目录 `[事件] Cerberus 无障碍覆盖与短信拦截Android银行木马.md`）。
* **真实下载样本**：
  * SHA-256：`a8ecd437766e7960bf5002c553dc047f50db750818bee1a3f0ffdff1633f0d1b`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_a8ecd437766e7960.apk`
  * 原始落盘样本与真机 UTG 取证目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Cerberus__a8ecd43776.apk`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Cerberus__a8ecd43776`
