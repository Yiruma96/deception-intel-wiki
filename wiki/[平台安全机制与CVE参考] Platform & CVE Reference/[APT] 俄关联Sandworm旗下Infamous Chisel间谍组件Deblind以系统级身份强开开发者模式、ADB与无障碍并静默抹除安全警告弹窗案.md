# [APT] 俄关联Sandworm旗下Infamous Chisel间谍组件Deblind以系统级身份强开开发者模式、ADB与无障碍并静默抹除安全警告弹窗案

* **攻击类型**：APT 军用移动间谍软件与系统级越权配置篡改（利用 Root 权限以系统应用身份静默激活开发者选项、ADB 与无障碍服务，并抹除第三方应用风险告警弹窗）
* **活跃时间与地区**：2023 年 8 月初由乌克兰安全局（SBU）首次披露，2023 年 8 月底英国 NCSC 及加、澳、美发布联合报告，2023 年 9 月 20 日 Lookout 发布深度逆向分析 · 乌克兰及俄乌冲突战场环境（主要针对接入乌克兰军方信息系统的 Android 设备） · 报告未披露具体感染设备数，确认样本未上架 Google Play
* **涉事软件与样本**：
  * **归因组织与工具链**：`Sandworm` APT（关联俄罗斯国防部总参谋部情报总局 GRU 下属特别技术主中心 GTsST）；恶意监控工具集 `Infamous Chisel`（含修改版 `DropBear` SSH 服务端与恶意 `netd`）；涉案 Android 监控组件 `Deblind`（Lookout 内部命名 `InfamousChiselSurv`）
  * **伪装包名与特权身份**：`com.android.system.update`，`AndroidManifest.xml` 中 `sharedUserId` 设为 `android.uid.system`，目标安装路径 `/system/priv-app`（面向 Android API 19 至 API 26，最高可在 API 28 / Android 9 上以受限方式运行）
  * **声明权限**：`WRITE_EXTERNAL_STORAGE`、`RECEIVE_BOOT_COMPLETED`、`FOREGROUND_SERVICE`、`BIND_ACCESSIBILITY_SERVICE`
  * **外传与远控通道**：`Deblind` 本身不直接外传数据，而是将采集日志落盘于 `/Android/data/com.android.system/cache/`，依赖 `Infamous Chisel` 中的修改版 `DropBear`（SSH 服务）与恶意 `netd` 外传，并通过扫描开放 5555 端口借助网络 ADB（ADB over TCP）建立后续远程接入

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：前置 Root 提权与系统分区植入

* **行为序列与强迫交互**：
  1. `Infamous Chisel` 工具集中的恶意 `netd` 组件通过替换设备原版 `netd` 守护进程获取系统 Root 权限。
  2. 攻击链借助 Root 权限将 `Deblind`（包名 `com.android.system.update`）植入 `/system/priv-app` 目录，并利用清单文件中的 `android.uid.system` 共享用户 ID 使之作为系统级应用（System App）运行，从而在无需向用户申请大量常规危险权限的前提下获得远超普通用户态应用的系统访问权。
  3. 经核验，该样本从未在 Google Play 上架。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：系统级强制开启 ADB、开发者选项与无障碍服务

* **行为序列与强迫交互**：
  1. 恶意应用通过开机自启且可被外部进程拉起的导出类 `FS`、默认启动类 `MainActivity` 以及前台服务类 `S`（可由 `MainActivity` 启动或由无障碍事件触发）反复检查并强制修改系统全局与安全配置。
  2. 通过 `su` 执行加密解密后的系统配置命令：若尚未开启 ADB 调试或开发者选项，则强制写入启用标志；前台服务 `S` 同时强行将 `com.android.system.update/.AS` 写入系统已启用无障碍服务列表并激活总开关，完全跳过用户态手动授权弹窗。
  3. 无障碍服务类 `AS` 的 `onAccessibilityEvent()` 方法还会专门监听按钮点击事件（`TYPE_VIEW_CLICKED`），当检测到控件文本以 `"[OpenVPN "` 开头时，再次核查并重新强制开启 ADB 与开发者选项，同时在 `SharedPreferences` 中递增计数器以统计 `OpenVPN` 按钮的点击次数。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程由系统级特权与 `su` 命令静默完成）。

#### 阶段 3：定向篡改第三方应用配置以抹除安全告警弹窗

* **行为序列与强迫交互**：
  1. 目标设备上的第三方安全或军用应用在检测到设备已开启 ADB 调试后，正常情况下会向用户弹出安全警示提示，引导其跳转至 Android 系统设置菜单关闭 ADB。
  2. `Deblind` 执行一系列硬编码特权命令，直接定位并修改相关军用应用的本地配置文件，强制关闭其针对“ADB 与开发者模式处于激活状态”的安全告警弹窗。
  3. 通过在端侧 UI 层面彻底屏蔽风险提示，使受害者在毫不知情、毫无界面异样感知的状态下持续处于调试开放与输入监控之中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（攻击意图为静默消音第三方应用既有的风险弹窗）。

#### 阶段 4：全量无障碍界面监听、加密落盘与外部协同外传

* **行为序列与强迫交互**：
  1. `AS` 类借助已激活的 `AccessibilityService` 持续捕获屏幕上的三类核心用户交互事件：`TYPE_VIEW_FOCUSED`（选中 GUI 元素）、`TYPE_VIEW_CLICKED`（点击按钮或其他控件）与 `TYPE_VIEW_TEXT_CHANGED`（文本编辑过程，在短信或通讯软件输入期间会逐步记录每一次字符变更直至还原完整消息内容）。
  2. `AS` 类中的 `getMap()` 与 `log()` 方法将事件日期、事件类型与文本内容（作为 `message` 字段）构建为 JSON 对象，经 AES 加密后存储至本地缓存路径 `/Android/data/com.android.system/cache/`。
  3. 攻击者可通过发送自定义的 `SYSTEM_UPDATE` Intent 动作，调用 `SHP` 类的 `getT()` 与 `setT()` 方法动态启停用户活动采集。
  4. 落盘日志由 `Infamous Chisel` 套件中的修改版 `DropBear` SSH 服务与恶意 `netd` 负责外传；同时，SBU 报告指出 Sandworm 攻击链会扫描开放 5555 端口的设备，利用网络 ADB 在同一网段内对受害终端实施后续访问。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **系统特权身份与权限声明**：
  * 包名：`com.android.system.update`
  * Manifest 共享 UID：`android.uid.system`（预期部署于 `/system/priv-app`）
  * 极简声明权限集：`WRITE_EXTERNAL_STORAGE`、`RECEIVE_BOOT_COMPLETED`、`FOREGROUND_SERVICE`、`BIND_ACCESSIBILITY_SERVICE`
* **硬编码命令加密与无障碍/系统配置篡改代码逻辑**：
  * `Deblind` 内部将需要通过 `su` 执行的系统命令进行 AES 加密与 Base64 编码保存；运行时将“调用类名称 + 方法名称 + 硬编码字符串”拼接后计算 MD5 作为 AES 解密密钥。
  * 在 `AS`、`FS`（导出且开机启动）与 `S`（前台服务）类中执行的核心系统配置命令（Lookout 逆向还原）：
    ```bash
    # 检查并强制开启 ADB 调试
    su -c settings get global adb_enabled
    su -c settings put global adb_enabled 1

    # 检查并强制开启开发者选项
    su -c settings get global development_settings_enabled
    su -c settings put global development_settings_enabled 1

    # 强制启用自身无障碍服务
    su -c settings put secure enabled_accessibility_services com.android.system.update/.AS
    su -c settings put secure accessibility_enabled 1
    ```
* **无障碍事件过滤与日志加密模块**：
  * `AS.onAccessibilityEvent()` 监控三类事件：`TYPE_VIEW_FOCUSED`、`TYPE_VIEW_CLICKED`、`TYPE_VIEW_TEXT_CHANGED`，并对前缀为 `"[OpenVPN "` 的 `TYPE_VIEW_CLICKED` 事件触发配置加固与 `SharedPreferences` 计数。
  * `AS.getMap()` 与 `AS.log()` 将收集的事件序列化为 JSON 并经 AES 加密写入 `/Android/data/com.android.system/cache/`。
  * `SHP.getT()` / `SHP.setT()` 响应自定义 `SYSTEM_UPDATE` Intent 控制采集开关状态。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Deblind Analyzed: Dissecting Russian Sandworm APT's Infamous Chisel Android Spyware Enabling ADB, Accessibility & Suppressing Warnings - Lookout](https://www.lookout.com/threat-intelligence/article/russian-sandworm-apt-infamous-chisel-deblind-spyware)
