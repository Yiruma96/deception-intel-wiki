# [事件] Android PluginPhantom滥用DroidPlugin免安装加载无障碍木马（Unit42）

* **攻击类型**：模块化 Android 间谍木马 · 滥用 DroidPlugin 插件化框架免安装热加载与无障碍服务（AccessibilityService）诱骗授权/自动点击/按键记录
* **活跃时间与地区**：2016 年 11 月 30 日由 Palo Alto Networks Unit 42 公开披露（系 2016 年 7 月 TrustLook 披露的 `Android.Trojan.Ihide` 后续演进家族，二者共用同一签名证书与包名）；位置插件专门适配中国大陆两大主流导航应用（百度地图 Baidu Maps 与高德地图 Amap Maps）坐标系；原文披露 9 个关联样本 SHA-256 哈希与 9 个内置插件模块。
* **涉事软件与样本**：
  * **恶意家族**：`PluginPhantom`（演进自 `Android.Trojan.Ihide`）
  * **宿主应用**：包名 `com.android.adapi`，内置自定义无障碍服务 `AutoService`
  * **滥用框架**：开源应用级虚拟化/插件代理框架 `DroidPlugin`
  * **内置插件模块（9 个 APK 嵌入宿主 `assets` 目录）**：3 个核心插件（`task`、`update`、`online`）+ 6 个功能窃密插件（`file`、`location`、`contact`、`camera`、`radio`、`wifi`）
  * **C2 域名与通信节点**：`1519j010g4[.]iok[.]la`、`58[.]222.39.215:8088/dmrcandroid/ws/httpsData/command`
  * **高危组件与存储路径**：`AccessibilityService`（`AutoService`）、AIDL 接口（`AbsAidl`、`ClientAidl`、`InfoAidl`、`PluginAidl`）、Content Provider（`content://***.task.cntPrv/Command`、`CmdRespond`、`CmdRespondFile`）、录音落盘路径 `/sdcard/AndroidMedia/.audio/record`
  * **样本 SHA-256 哈希（9 个）**：
    * `002e568047074093ca43153b806fb29ec60bcf1b3040487f8ec727ace1209316`
    * `1f739108dc2a6520ad736249cd8ed0dbc674e59e687337005b3fa3ab52956bb2`
    * `1fe181823dbab09aee5cc72b83822977c64ec17cdbf739f5e6edf9b2f5697d11`
    * `8255149b6d3ffaa029c6302659aec00d17418fefc5cde9572fbf23bb996d9fde`
    * `91f7d9663d259b0c57619bbdd73fb763b6567cce0c1ae05542d8f55644e12d20`
    * `92b6a68ea66c73d5d05dff7d8d290ea8ba242846b05d6d4e2e477eb662944cac`
    * `b642b9de56218696cf5fe7f47aa914bfe3fec22a754d68c03e0e8d130efbb14f`
    * `d56f9157d5b9aabd01bc0476c1a5e5e398a90c75efb9da37f0f7fcaf61b896b8`
    * `e4977499171b475e8fd450477574b36b8d1bf0af62a5782fb77c702bcf4fb408`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：宿主应用安装与 DroidPlugin 免安装热加载插件

* **行为序列与强迫交互**：
  1. 受害者设备上安装 `PluginPhantom` 宿主 APK（`com.android.adapi`）。该宿主应用仅充当控制器与入口点，预先声明好桩组件（Stub Components）与权限，将所有核心间谍功能拆分为 9 个独立插件 APK 隐藏在宿主 `assets` 资源目录中，从而使宿主自身逻辑在静态检测下显得相对干净。
  2. 初始化阶段，宿主应用调用开源框架 `DroidPlugin`，无需经过系统常规 APK 安装确认界面，直接将 `assets` 目录中的 9 个 APK（3 个核心插件 `task`、`update`、`online` 与 6 个窃密插件 `file`、`location`、`contact`、`camera`、`radio`、`wifi`）作为插件加载并启动其入口服务。
  3. 宿主与全部插件在相同 UID 下以不同 PID 运行，并通过 `AlarmManager` 定时重启插件入口服务以维持后台保活。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段安装前引流话术。

![阶段 1 实景（报告原图）：PluginPhantom 宿主 com.android.adapi、9 个内置插件 APK 与远程 C2 服务器的交互架构](../../../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--004a2325bf_e1844212.png)

#### 阶段 2：伪装“内存清理服务”诱导开启无障碍权限

* **行为序列与强迫交互**：
  1. 宿主应用内注册了一个继承自 `AccessibilityService` 的自定义服务 `AutoService`，用于拦截系统全部 GUI 事件。
  2. 为骗取无障碍服务授权，木马在服务描述页面中将自身伪装成提升设备速度的「内存清理服务（Memory cleaning service）」，强调“开发者强烈建议开启此服务”，并专门追加一条隐私承诺提示以打消受害者疑虑，指引受害者点击右上角开关并确认开启。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务诱导开启界面（英文界面）】**
> * `"Memory cleaning service"`（内存清理服务）
> * `"System services, clean up the process of running the system in the process of garbage, developers strongly recommended to open this service, is conducive to the system to run faster. click on the upper right corner switch, and confirm. tip: we will protect the interests of users, not through the auxiliary function to collect your privacy, please rest assured that the use of."`（系统服务，清理系统运行过程中的垃圾，开发者强烈建议开启此服务，有利于系统运行更快。请点击右上角开关并确认。提示：我们将保护用户利益，不会通过辅助功能收集您的隐私，请放心使用。）

![阶段 2 实景（报告原图）：PluginPhantom 伪装成 Memory cleaning service 的无障碍服务诱导授权页面](../../../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--004a2325bf_640c7b7f.png)

#### 阶段 3：无障碍自动点击授权弹窗与跨进程 UI 按键记录

* **行为序列与强迫交互**：
  1. 无障碍权限生效后，宿主的 `AutoService` 针对特定应用包名和 Activity 类名执行两项界面劫持操作：
  2. **自动授予权限**：当系统或应用弹出授权确认对话框时，一旦可点击按钮的文本匹配 `this.b` 中的预置关键词，或复选框文本匹配 `this.c` 中的 `"Don’t show this again"`（不再显示），木马立即自动完成勾选与点击授权。
  3. **输入内容记录**：`task` 插件通过 AIDL 接口 `AbsAidl` 向宿主下发指令，`AutoService` 遍历目标界面 UI 树的所有叶子节点，记录 `EditText` 等输入框的文本与窗口 ID 实现按键记录（注：对于 `password` 属性为 `true` 的密码输入框，节点文本返回为空，无法直接记录）。
* **真实诱骗原话 / 界面文案**：原文未披露额外诱导弹窗话术；木马通过无障碍自动匹配并点击 `"Don’t show this again"`（不再显示）等授权确认控件。

#### 阶段 4：C2 指令分发、六大插件全量窃密与动态热更新

* **行为序列与强迫交互**：
  1. **C2 建连**：`online` 插件先通过 UDP Socket 向远端发送 `java.util.UUID.randomUUID()` 生成的 UUID 完成 `"ThrowOut"` 探测，成功后通过 WebSocket 连接 `58[.]222.39.215:8088/dmrcandroid/ws/httpsData/command` 上传屏幕状态、电量、可用内存并拉取指令。
  2. **任务调度与窃密**：`task` 插件经宿主桥梁获取指令后，借助 Content Provider（如 `content://***.task.cntPrv/Command`）协调 6 个窃密插件行动：
     - `file`：扫描指定目录及外置存储媒体文件元数据（文件名、类型、大小、创建与修改时间、路径、可读状态），并支持下载或删除文件（如设备已有 root 权限则借用，但当前样本未内置本地提权漏洞利用）。
     - `location`：在 Android 4.4 以下可自动开启 GPS、Android 5.0 及以下可开启移动数据与 Wi-Fi，采集精/粗定位并转换为百度地图与高德地图坐标系。
     - `contact`：按远程下发的特定号码拦截来电和短信（自动关闭铃声、熄屏并删除通话记录以防被察觉），窃取通话记录、设备 ID、手机及 SIM 卡通讯录（含已删除联系人），并在查询话费余额后向指定号码发送短信。
     - `camera`：利用全屏透明无标题 Activity 与 `0.1×0.1` 尺寸的 `SurfaceView` 在后台隐蔽调用前后摄像头拍照；若获取 root 权限则运行 `screencap -p` 截屏。
     - `radio`：按远程指令或通话呼入/呼出触发后台录音（若检测到其他应用正在录音则回避以免冲突暴露），录音存至 `/sdcard/AndroidMedia/.audio/record` 并通过 `CmdRespondFile` 回传 `task` 插件上传。
     - `wifi`：窃取 Wi-Fi SSID、密码、IP 与 MAC 地址、已装软件列表、运行进程及浏览器历史与书签。
  3. **免重装热更新**：若指令类型为 `"update"`，`task` 插件拉起 `update` 插件下载新版本插件 APK，并通过 `ClientAidl`、`InfoAidl` 与 `PluginAidl` 通知宿主重新加载并拉起新插件，实现无需重新安装宿主即可升级恶意模块。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段话术（全程通过后台与透明无标题界面隐藏执行）。

---

### 真实样本静态逆向与代码对抗特征

* **DroidPlugin 五大虚拟化对抗机制**：
  1. **Shared UID**：所有动态加载的插件 APK 与宿主共用同一 UID，绕过跨应用安装隔离。
  2. **预定义桩组件与权限（Pre-defined stub components and permissions）**：宿主在 `AndroidManifest.xml` 中预先声明完整权限与组件桩，插件按需占用。
  3. **动态代理 Hook（Dynamic Proxy Hook）**：宿主 Hook 插件的 API 调用，使 Android 系统认定所有 API 请求和组件动作均源自合法宿主。
  4. **接管资源加载（Resource loading）**：由宿主接管未安装插件进程的静态资源加载。
  5. **组件生命周期管理（Component Lifecycle Management）**：插件组件销毁时同步销毁对应的宿主桩组件。
* **隐蔽 IPC 与数据共享通道**：
  * 使用 `Intent` 与 `AlarmManager` 轮询拉活插件入口服务；使用 AIDL 接口 `AbsAidl`（下发键盘钩子指令）、`ClientAidl`、`InfoAidl`、`PluginAidl`（同步插件更新信息）；使用 Content Provider URI `content://***.task.cntPrv/Command`、`content://***.task.cntPrv/CmdRespond`、`content://***.task.cntPrv/CmdRespondFile` 在 `task` 与功能插件间传递指令与窃密文件。
* **后台隐蔽拍照与截屏参数**：
  * 后台拍照采用 `0.1×0.1` 极小尺寸 `SurfaceView` 搭配透明主题且无标题（transparent theme and no title）的全屏 Activity 掩盖预览画面；root 环境下调用 `screencap -p` 命令截屏。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Unit 42 — PluginPhantom: New Android Trojan Abuses DroidPlugin Framework](https://unit42.paloaltonetworks.com/unit42-pluginphantom-new-android-trojan-abuses-droidplugin-framework/?pdf=print&lg=en&_wpnonce=1c1e6e5cb3)
