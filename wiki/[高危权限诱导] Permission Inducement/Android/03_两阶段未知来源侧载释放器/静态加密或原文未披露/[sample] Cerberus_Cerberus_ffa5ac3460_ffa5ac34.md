# [sample] Cerberus（Flash Player / ffa5ac34）加密二阶段载荷反射装载与无描述服务名诱导开启无障碍案

* **攻击类型**：高危权限诱导 · Android 银行木马多阶段加密加载与无障碍服务权限滥用
* **活跃时间与地区**：2019 年（源自 `MalRadar_2014_2021` 样本池，关联 ThreatFabric 2019 年 Cerberus 银行木马早期公开情报） · 面向英语受众（伪装 Adobe Flash Player） · 静态层面同池同类样本共 8 个
* **涉事软件与样本**：伪装桌面名 `Flash Player`｜包名 `com.mwmnfwt.arhkrgajn`（实际混淆代码包 `com.iuolnsaork.itfets`）｜恶意家族 `Cerberus`｜无障碍服务名 `Flash Player Service`（类名 `com.mwmnfwt.arhkrgajn.lupurnjzcfr.QCDwtYULzO`）｜设备管理器名 `System Driver`（Receiver `rsvrjvalnoql.zGxVQqDnPap`）｜高危权限（`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`CALL_PHONE`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SEND_SMS`）｜SHA-256 `ffa5ac3460998e7b9856fc136ebcd112196c3abf24816ccab1fbae11eae4954c`（样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_ffa5ac3460998e7b.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：品牌伪装与加密二阶段载荷反射装载

* **行为序列与强迫交互**：
  1. 样本以 Adobe `Flash Player` 播放器身份诱导用户安装，桌面入口 Activity `com.mwmnfwt.arhkrgajn.wlIGbq` 未声明可见文本标签（`android:label` 为空），且资源目录无 `strings.xml` 或 HTML/布局文件。
  2. 用户点击桌面 `Flash Player` 图标冷启动后，进程初始化进入自定义 `Application` 类 `com.iuolnsaork.itfets.TDEaNE#onCreate`，随即调用 `com.iuolnsaork.itfets.FECTkBViqd#pluBZBWRcEOi()`。
  3. 加载器通过 `Class.forName`、`Field`/`Method` 反射机制与私有字节数组解密函数 `hKAkCZgIPvnL(byte[])` 解密类名和加载器名称，读取并装载隐藏在包内路径 `unknown/support/rcboawvrn`（463 KB，信息熵 8.0）及索引 `cache.txt` 指向的 `unknown/support/resources.lz`（258 KB）高熵二阶段加密载荷，由运行期解密后的载荷接管全部界面流转与诱导逻辑。
* **真实诱骗原话 / 界面文案**：

> **【桌面应用入口品牌伪装文案】**
> * `"Flash Player"`（Flash Player，冒充 Adobe Flash Player 播放器）

#### 阶段 2：端内诱导页面与无障碍开启指引

* **行为序列与强迫交互**：
  1. 加密二阶段载荷 `unknown/support/rcboawvrn` 解密运行后，隐藏真实业务与多个空标签/随机串标签 Activity（如 `rsvrjvalnoql.Oamndbqk`、`tiytemkez.PuRngQgIOPG`、`tiytemkez.yRlqHcGvQf` 等，配合 `Theme.Translucent.NoTitleBar`、`Theme.NoDisplay` 与 `excludeFromRecents` 隐藏界面流转），在运行期向用户呈现诱导开启无障碍服务的界面提示。
  2. 根据真机动态实测画面（`MR_171__ffa5ac3460`），应用启动后切入无障碍引导页面（组件名 `AzdwTPqtXIfh`），界面标题伪装为 `"Accessibility Service"`，列表展示 `"DOWNLOADED SERVICES"` 下的 `"Select to speak"`（`OFF`）、高亮灰底选中的 `"Flash Player Service"`（`OFF`）、`"Switch Access"`（`OFF`）与 `"TalkBack"`（`OFF`），底部放置显眼的圆形右箭头按钮与 `"Enable 'Flash Player Service'"` 按钮，引导用户完成开启操作；同时通知栏出现意译为「数据未备份/立即添加备份账户」的提示横幅协同催促。
* **真实诱骗原话 / 界面文案**：

> **【运行期端内无障碍诱导页面实采文案】**
> * 页面标题：`"Accessibility Service"`（无障碍服务）
> * 高亮诱导服务项：`"Flash Player Service"`（Flash Player 服务）
> * 底部引导按钮：`"Enable 'Flash Player Service'"`（启用“Flash Player Service”）

![阶段 2 实景（本机实拍）：MR_171__ffa5ac3460 真机实采单帧界面，展示伪装为 Accessibility Service 的列表引导页，高亮选中 Flash Player Service (OFF)，底部配合大号箭头按钮与 Enable 'Flash Player Service' 提示](../../../../assets/samples/android/ffa5ac346099_utg_storyboard.png)

#### 阶段 3：跳转系统无障碍列表与“空白描述”混淆授权

* **行为序列与强迫交互**：
  1. 载荷内运行期解密并调用系统无障碍设置跳转（静态 DEX 中 `ACTION_ACCESSIBILITY_SETTINGS` 常量因字节数组加密而无法明文检索），将用户引导至系统“无障碍”服务列表。
  2. 在系统列表中，该服务以 `"Flash Player Service"`（类名 `com.mwmnfwt.arhkrgajn.lupurnjzcfr.QCDwtYULzO`）展示，但配置文件 `res/xml/oyfamrcbayz.xml` 故意不声明 `android:description`，导致系统列表内服务名下方说明区完全空白，掩盖其实际索要全屏窗口读取权限的真实意图。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表展示文案】**
> * `"Flash Player Service"`（Flash Player 服务；说明区未配置 `android:description`，呈空白状态）

#### 阶段 4：获权后的窗口读取、设备管理反卸载与通信窃取

* **行为序列与强迫交互**：
  1. 用户开启 `Flash Player Service` 无障碍服务后，`res/xml/oyfamrcbayz.xml` 授予的 `canRetrieveWindowContent=True` 与 `flagReportViewIds` 权限即刻生效，且监听范围未限定 `packageNames`（全局通配），使木马能够读取所有前台应用窗口内容与控件 ID，为后续银行木马覆盖层攻击与自动确认提供条件。
  2. 同时样本声明了设备管理器 Receiver `rsvrjvalnoql.zGxVQqDnPap`，刻意将其标签伪装为 `"System Driver"`（系统驱动），配置文件 `res/xml/yodnzh.xml` 申请了 `force-lock`（强制锁屏）与 `wipe-data`（擦除数据）策略，并注册 `PACKAGE_ADDED`、`PACKAGE_REMOVED`、`USER_PRESENT`、`BOOT_COMPLETED` 等高优先级广播接收器，配合 `CALL_PHONE`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 权限实现持久化驻留、反卸载抵抗与短信/通话窃取（具体自点确认或 `GLOBAL_ACTION_BACK` 阻断撤权实现位于加密载荷 `rcboawvrn` 中）。
* **真实诱骗原话 / 界面文案**：

> **【设备管理器伪装身份标签】**
> * `"System Driver"`（系统驱动，用于掩盖设备管理器激活请求）

---

### 真实样本静态逆向与代码对抗特征

* **静态加密与反射加载对抗**：
  * `AndroidManifest.xml` 声明的组件包名 `com.mwmnfwt.arhkrgajn.*` 在 `classes.dex` 中完全不存在；`classes.dex` 内实际仅包含高度混淆的 `com.iuolnsaork.itfets.*`（共 729 个类，类名与方法名均随机化，例如 `hKAkCZgIPvnL` 存在 38 个重载方法）。
  * 所有字符串均以 `new byte[]{...}` 形式存储并在运行期经私有解密函数还原，导致 `ACCESSIBILITY_SETTINGS`、`DexClassLoader` 等敏感常量在静态文本搜索中全部为零命中。
  * 资源层面 `res/values/` 下无 `strings.xml`，`resources.arsc` 不含任何用户可见文案（仅含 `ConstraintLayout` 属性名与图标路径），`assets` 下无 HTML/JS/布局文件；二阶段业务代码与文案全部藏匿于 `unknown/support/rcboawvrn`（463 KB，熵值 8.0，常规 zlib/xor 不可解）与 `unknown/support/resources.lz`（258 KB，高熵）及 `cache.txt`（内容为 `support/resources.lz`）与 5 个 36–43 字节随机名索引文件中。
* **多组件身份隐藏与混淆**：
  * 多个 Activity 的 `android:label` 设为空串（`rsvrjvalnoql.Oamndbqk`、`tiytemkez.PuRngQgIOPG`、`tiytemkez.yRlqHcGvQf`）或随机无意义串（`qvcuwyhrdpft`、`nwbyaobqu`、`urkyqeotw`、`mfpwarehvs`、`ojuzjcqyazmd`、`nsjujsyjg`、`sutgnj`、`weldusqvtbhm`），并启用 `Theme.Translucent.NoTitleBar`、`Theme.NoDisplay` 与 `excludeFromRecents`。
  * 无障碍配置 `res/xml/oyfamrcbayz.xml` 未声明 `android:description`，仅设置 `canRetrieveWindowContent=true` 与 `flagReportViewIds`（`canPerformGestures=False`、`isAccessibilityTool=False`、`targetSdkVersion=27`）。
* **核心代码与文件锚点**：
  * 桌面入口：`AndroidManifest.xml` 中 `com.mwmnfwt.arhkrgajn.wlIGbq`（`action.MAIN` / `category.LAUNCHER`）。
  * 反射加载链：`com.iuolnsaork.itfets.TDEaNE#onCreate` → `com.iuolnsaork.itfets.FECTkBViqd#pluBZBWRcEOi`（通过 `zpHMWTo`、`irEqhLireVlp` 字段及 `hKAkCZgIPvnL(byte[])` 反射装载隐藏类）。
  * 二阶段载荷：`unknown/support/rcboawvrn`、`unknown/support/resources.lz`、`unknown/support/cache.txt`。
  * 无障碍与设备管理配置：`res/xml/oyfamrcbayz.xml`、`res/xml/yodnzh.xml`、`AndroidManifest.xml` 中服务 `QCDwtYULzO` 与接收器 `zGxVQqDnPap`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cerberus: A new banking Trojan from the underworld (ThreatFabric)](https://www.threatfabric.com/blogs/cerberus-a-new-banking-trojan-from-the-underworld.html)
* **真实下载样本**：
  * 完整 SHA-256：`ffa5ac3460998e7b9856fc136ebcd112196c3abf24816ccab1fbae11eae4954c`
  * 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_ffa5ac3460998e7b.apk`
  * 本地磁盘原样路径：[Cerberus__ffa5ac3460.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Cerberus__ffa5ac3460.apk)
