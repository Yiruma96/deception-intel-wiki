# [sample] GodFather 版本号伪装、8 秒重跳三星无障碍深链与假隐私承诺 VNC 远控样本（`com.rduzmauwns.jieliysagr` / `0b72c225`）

* **攻击类型**：其他用户行为诱骗（无障碍诱导、伪装系统通知与 VNC 远控窃密） · 版本号桌面伪装、8 秒周期重拉三星无障碍设置页、盗用开源 VNC“隐私零记录”话术及全栈通讯录/短信/录屏窃密 Android 木马
* **活跃时间与地区**：2023 年（关联 GodfatherTech 182 家银行覆盖层木马系列） · 英语/俄语等多语种配置（通知渠道标识 `Channel_RU`、Base64 多语言常量表） · 样本文件大小 `7,559,177` 字节，含 `8` 个 DEX 与 `8` 个四架构原生 `.so` 库，真机 UTG 已复现 `3` 节点 / `6` 边强迫交互闭环
* **涉事软件与样本**：
  * **恶意家族**：`GodFather`
  * **样本元数据**：包名 `com.rduzmauwns.jieliysagr`，桌面伪装名为系统更新版本号 `apkversion1.1.5.43`，通知渠道伪装为 `Birthday Notification`（`Channel_RU`），签名证书为平台测试密钥 `META-INF/PLATFORM.RSA`，SHA-256 `0b72c22517fdefd4cf0466d8d4c634ca73b7667d378be688efe131af4ac3aed8`
  * **无障碍与远控核心组件**：无障碍服务类 `net.godfather.thegodfather.InputService`（`canRetrieveWindowContent=True`、`canPerformGestures=True`、`isAccessibilityTool=False`），原生库 `lib.godfat.so` 与 `lib.vncserver.so`（端口 `5900` 实时 VNC 接管）
  * **共现高危权限与 API**：`CALL_PHONE`、`PACKAGE_USAGE_STATS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SEND_SMS`、`BIND_DEVICE_ADMIN`（`DeviceAdmin`）、`dispatchGesture`、`MediaProjection`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/GodFather_0b72c22517fdefd4.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：版本号桌面伪装与启动闪退隐藏图标

* **行为序列与强迫交互**：
  1. 样本以系统更新版本号 `apkversion1.1.5.43` 作为桌面显示名称进行伪装投递。
  2. 用户点击启动后，入口 `aJtzcrQbcpuSYfz.onCreate` 闪现主界面 `activity_main` 随即调用 `finish()` 退出，并隐藏桌面图标以隐匿存在。
  3. 随后样本转入前台服务 `oOtKGjRwtXrmkBi` 持续驻留后台，开始进入定时循环检测状态。
* **真实诱骗原话 / 界面文案**：

> **【桌面伪装应用名称】**
> * `"apkversion1.1.5.43"`

#### 阶段 2：8 秒递归循环强拉通知与伪装“生日/更新”提醒

* **行为序列与强迫交互**：
  1. 前台服务 `oOtKGjRwtXrmkBi`（`oOtKGjRwtXrmkBi#get_Re` / `$1#run`）通过 `Handler.postDelayed(8000L)` 启动 8 秒周期无限递归调度，持续调用 `checkAccess` 检测无障碍授权状态。
  2. 若尚未获得无障碍权限，样本每隔 8 秒向用户推送伪装为 `Birthday Notification`（`Channel_RU`）的系统通知，标题显示为 `apkversion`，正文由常量表 `bILaDoCplTgvihx` Base64 解码生成，诱导点击并强行拉起落地页 `YMKZTaiAbRBPnYf`。
* **真实诱骗原话 / 界面文案**：

> **【伪装系统通知渠道与通知文案（Base64 解码）】**
> * 通知渠道名：`"Birthday Notification"`
> * 通知标题：`"apkversion"`
> * 通知正文：`"Please activate for updates to be active"`（请激活以保持更新处于活动状态）

#### 阶段 3：直跳三星厂商无障碍深链高亮条目与开源 VNC“零记录”假承诺

* **行为序列与强迫交互**：
  1. 落地页 `YMKZTaiAbRBPnYf#onCreate` 优先解析并拉起三星厂商专用无障碍安装服务页面 `com.samsung.accessibility.installed_service`（非三星设备则回退至标准 `ACTION_ACCESSIBILITY_SETTINGS`）。
  2. 跳转 Intent 携带 `:settings:fragment_args_key="<pkg>/net.godfather.thegodfather.InputService"` 参数，使系统设置页面自动滚动并精准高亮定位到木马自身的无障碍条目，同时在屏幕居中叠加弹出 Toast 提示用户开启权限。
  3. 样本在 `strings.xml#L65` 中直接盗用开源 VNC 软件的良性隐私声明文本作为无障碍服务说明，向受害者做出“所有输入绝不记录、保存或共享”的虚假安全承诺，欺骗用户完成授信。
* **真实诱骗原话 / 界面文案**：

> **【无障碍设置页居中 Toast 引导文案】**
> * `"Enable access for 'apkversion1.1.5.43'"`（为 'apkversion1.1.5.43' 开启访问权限）
>
> **【盗用开源 VNC 的虚假隐私承诺文案（`strings.xml#L65`）】**
> * `"All entered input is directly posted to Android, no input is logged, saved or shared."`（所有输入的内容都将直接发送至 Android 系统，不会记录、保存或共享任何输入。）

#### 阶段 4：启动原生 VNC 远控、屏幕捕获与全量通信窃密

* **行为序列与强迫交互**：
  1. 一旦用户开启无障碍服务并激活 `DeviceAdmin` 设备管理器防卸载，后台 `MainService` 立即调用 `vncStartServer` 拉起原生库 `lib.vncserver.so`（监听端口 `5900`）与 `MediaProjection` 屏幕投射，配合 `dispatchGesture` 实现远程屏幕监视与实时手势控制。
  2. 依托 `CALL_PHONE`、`PACKAGE_USAGE_STATS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`RECORD_AUDIO` 等高危权限，样本具备拦截短信验证码、窃取通讯录与环境录音及拨打电话的能力；此前分析亦关联其面向银行与加密钱包的覆盖层窃密体系（静态层面本地无预置 HTML 或外联 URL，覆盖页需运行时动态加载）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **包体与多架构原生库**：APK 大小 `7,559,177` 字节，ZIP 共 679 个条目，未加壳，包含 `8` 个 DEX 文件与 `8` 个原生 `.so` 动态库（包含四架构 `lib.godfat.so` 与 `lib.vncserver.so`），由平台测试密钥 `META-INF/PLATFORM.RSA` 签名。
* **关键类与方法逆向锚点**：
  * `aJtzcrQbcpuSYfz#onCreate`：闪现 `activity_main` 后立即 `finish()` 并隐藏桌面图标；
  * `oOtKGjRwtXrmkBi#get_Re` / `$1#run`：通过 `Handler.postDelayed(8000L)` 每 8 秒循环检查 `checkAccess` 并推送通知；
  * `YMKZTaiAbRBPnYf#onCreate`：构造三星无障碍深链 `com.samsung.accessibility.installed_service` 及 `:settings:fragment_args_key` 高亮参数；
  * `bILaDoCplTgvihx`：存储多语言 Base64 编码诱骗字符串常量表；
  * `net.godfather.thegodfather.InputService` 与 `MainService`（`vncStartServer`）：无障碍交互控制与 `lib.vncserver.so`（端口 `5900`）服务启动；
  * `strings.xml#L65`：内置虚假隐私说明文本 `"All entered input is directly posted to Android, no input is logged, saved or shared."`。
* **静态资产边界**：DEX 与资源字符串中命中 `bank`、`cvv`、`credential` 等金融关键词及 `dispatchGesture`、`MediaProjection`、`READ_SMS/SEND_SMS`、`BIND_DEVICE_ADMIN` 能力；但包内本地 `html_assets` 与外联 `urls` 均为空，静态未见离线 HTML 登录框文件，且部分多语种自动点击行为需结合动态运行观测确认。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇基于本地落盘实样深度静态逆向与真机 UTG 复现档案整理；关联家族事件参见库内 `[事件] GodfatherTech教父科技与飞鹰框架182家银行覆盖层.md`）
* **真实下载样本**：
  * **完整 SHA-256**：`0b72c22517fdefd4cf0466d8d4c634ca73b7667d378be688efe131af4ac3aed8`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/GodFather_0b72c22517fdefd4.apk`
  * **关联归档文件与真机目录**：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\GodFather__0b72c22517.apk`；真机 UTG 审计目录 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\GodFather__0b72c22517`
