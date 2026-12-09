# [sample] SharkBot 伪装杀软「Antivirus, Super Cleaner」错拼关键词逃逸与伪开关手指浮层样本剖析（dd0641f2）

* **攻击类型**：Android 高危权限诱导 · 假杀毒清理工具伪装 + 云控 `atsFull` 触发无取消弹窗 + 伪开关手指半透明遮罩 + 刻意错拼文本对抗（SharkBot）
* **活跃时间与地区**：2022 年首次捕获 · 面向英文 Android 用户群 · 单包实样独立剖析（未加壳单 DEX 共 `3,154,812` 字节，包体 `14,112,506` 字节，Manifest 声明 `35` 项权限）
* **涉事软件与样本**：伪装应用名 `Antivirus, Super Cleaner`（描述文案中冒称 `Super Cleaner` 与 `Clean master`） · 包名 `com.abbondioendrizzi.antivirus.supercleaner` · 恶意家族 SharkBot · 无障碍服务名 `Antivirus, Super Cleaner`（`android:label=@string/app_name`，运行于 `:BackgroundService` 进程） · 共现高危权限 `BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS` · SHA-256 `dd0641f261d75864b164a7f963b45dc43c6c815ad01e5f51c29504c668e6d5ec` · 本地样本总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_dd0641f261d75864.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：杀软清理界面伪装与虚假病毒扫描恐吓

* **行为序列与强迫交互**：
  1. 受害者启动伪装为手机杀毒与清理加速工具的 `Antivirus, Super Cleaner`（`com.abbondioendrizzi.antivirus.supercleaner`），主界面展示内存占用 `35%`、存储占用 `6%` 及 `Junk files`、`CPU Cooler`、`Phone boost`、`Antivirus`、`Power Saving`、`Game Booster` 六项工具入口。
  2. 点击相关功能后可触发外部存储授权弹窗，进入 `AntivirusActivity` 后模拟安全扫描进度（`89%`），将正常系统组件（实测画面中出现 `com.google.android.googlequicksearchbox`）标记为红色风险提示，随后跳转至 `ResultAcitvity` 展示绿色盾牌 `"SAFE! ALL RISKS ARE RESOLVED"` 与垃圾清理、降温、加速、省电引导项，诱导用户信任其安全工具身份。
* **真实诱骗原话 / 界面文案**：

> **【主界面与虚假安全扫描界面实测文案】**
> * `"Antivirus, Super Cleaner"`（应用标题）
> * `"Memory used"` / `"Storage used"`（“已用内存” / “已用存储”）
> * `"Safety Scanning"`（“安全扫描中”）
> * `"SAFE! ALL RISKS ARE RESOLVED"`（“安全！所有风险已解决”）
> * `"JUNK FILES - Delete unnecessary data, cache files, redundancy, ads"` / `"CLEAN"`（“垃圾文件——删除不必要的数据、缓存文件、冗余与广告” / “清理”）
> * `"CPU COOLER - Reduce device temperature to save battery"` / `"COOLING"`（“CPU 降温——降低设备温度以节省电量” / “降温”）
> * `"PHONE BOOST - Improve performance, free up memory"` / `"BOOST"`（“手机加速——提升性能，释放内存” / “加速”）

![阶段 1 实景（本样本实采）：Antivirus, Super Cleaner 真机动态运行 8 帧序列，展示主界面 35% 内存/6% 存储面板、Permission Needed / Grant Now 弹窗、系统存储授权框、Safety Scanning 扫描页及 SAFE! ALL RISKS ARE RESOLVED 结果页](../../../../assets/samples/android/dd0641f261d7_utg_storyboard.png)

#### 阶段 2：云控 `atsFull` 触发无取消按钮原生弹窗

* **行为序列与强迫交互**：
  1. 样本在每次触发 `onResume` 时核验远端会话（SESSION）中的 `atsFull` 云控标记；当远端未开启 `atsFull` 时无障碍引导保持静默（这也是动态沙箱环境中未直接触发无障碍授权页的原因）。
  2. 一旦云控 `atsFull` 激活，应用在冷启动或功能点击时弹出与实测第 3 帧同构的 `Permission Needed` 原生弹窗（顶部为机器人图标动画），仅保留唯一的蓝色 `"Grant Now"` 按钮，无任何取消或跳过出口；用户拒绝或返回后反复重弹。
* **真实诱骗原话 / 界面文案**：

> **【原生权限引导弹窗文案】**
> * `"Permission Needed"`（“需要权限”）
> * `"Grant Now"`（“立即授予”）
> * `"Grant access to the external storage memory in the device"`（实测第 3 帧存储权限诱导正文：“授予访问设备外部存储内存的权限”）

#### 阶段 3：跳转系统无障碍设置并压栈伪开关手指浮层

* **行为序列与强迫交互**：
  1. 用户点击 `"Grant Now"` 跳转至系统无障碍设置页后，应用立即在系统设置界面上方压栈叠加半透明高仿引导遮罩。
  2. 该遮罩绘制了模拟的开关控件与手指点击动画指引，直观引导用户在系统列表项中找到 `Antivirus, Super Cleaner` 并点击开启开关。
* **真实诱骗原话 / 界面文案**：原文未单独摘录该伪开关浮层的逐字文案，主要以伪开关控件图示与手指点按引导动画实施交互诱导。

![阶段 3 实景（同序列机制参照）：系统无障碍列表页顶部并发叠加跨窗引导卡片与后台运行权限框参照，还原系统设置页上方叠加催权提示的压栈交互形态](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 4：无障碍说明空行推挤、错拼逃逸与系统警告消解

* **行为序列与强迫交互**：
  1. 在系统无障碍服务详情页，其 `android:description` 文本在开头与段落间插入 `\n \n` 连续空行，把涉及权限用途与系统风险的关键说明挤出可视区域，同时文案冒称 `"Super Cleaner"` 与 `"Clean master"`。
  2. 正文将无障碍能力包装为仅用于“深度清理隐藏垃圾与休眠耗电应用”，并预先要求用户“接受 Android 系统警告”，主动削弱系统安全警示弹窗的阻断效果。
  3. 文本中刻意制造多处拼写错误——将 `Accessibility` 错拼为 `Accessiblility`、将 `warnings` 错拼为 `warinings`、将 `other` 错拼为 `orther`，以规避基于固定关键词匹配的静态规则检测。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 样本在无障碍 `description` 中冒称 `"Super Cleaner"` 与 `"Clean master"`，宣称无障碍权限仅用于「深度清理隐藏垃圾与休眠耗电应用」，并预先要求用户「接受 Android 系统警告」（含刻意错拼词 `"Accessiblility"`、`"warinings"`、`"orther"` 及 `\n \n` 连续空行排版推挤）。

#### 阶段 5：获权后自动退出设置页与跨应用 ATS 自动转账

* **行为序列与强迫交互**：
  1. 用户完成无障碍授权后，恶意服务立即执行 `GLOBAL_ACTION_BACK` 自动退出系统无障碍设置页，缩短用户在系统权限页停留并立即撤权的窗口。
  2. 随后 `:BackgroundService` 进程中的无障碍服务依据远端下发脚本，在第三方应用与手机银行界面执行跨应用自动点击与本机自动转账（ATS）操作。
* **真实诱骗原话 / 界面文案**：本阶段为后台静默自动化执行，原文未披露额外诱导话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制与权限实证**：APK 总体积 `14,112,506` 字节，未加壳（`packer_hits` 为空），仅包含 `1` 个 `classes.dex`（`3,154,812` 字节）；`AndroidManifest.xml` 明文声明 `35` 项权限，包含 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW` 与 `WRITE_SETTINGS`。
* **对抗规避机制**：
  * **云控门控**：依赖远端会话 `atsFull` 标记决定是否触发无障碍弹窗序列，可规避无云控下发环境的自动化沙箱动态检测。
  * **关键词错拼与空行推挤**：在无障碍服务说明中将核心词刻意拼错为 `Accessiblility`、`warinings`、`orther`，配合 `\n \n` 换行推挤可视区及预先消解系统警告的话术。
  * **并行功能模块嵌入**：包内同时并行嵌入 `com.security.applock.*`（应用锁模块，含独立 `SplashActivity`）作为伪装掩护。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本案为本地捕获安装包独立静态与实测剖析档案，未关联外部单篇网页报告。
* **真实下载样本**：
  * 完整 SHA-256：`dd0641f261d75864b164a7f963b45dc43c6c815ad01e5f51c29504c668e6d5ec`
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_dd0641f261d75864.apk`
