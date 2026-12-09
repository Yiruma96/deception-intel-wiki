# [事件] BusyGasper安卓间谍木马诱导权限绕过Doze休眠并采集触控坐标与传感器快照窃取聊天密码案

* **攻击类型**：物理接触/隐蔽植入型 Android 间谍软件（Spyware） · 多组件权限滥用、Doze 休眠白名单绕过、悬浮层触控坐标截屏键盘记录与多通道远程控端
* **活跃时间与地区**：约 2016 年 5 月起持续活跃至 2018 年 8 月卡巴斯基披露 · 俄罗斯（卡巴斯基检测统计显示受害者少于 10 人且均位于俄罗斯，FTP 命令文件名含 `Jana`、`SlavaAl`、`Nikusha` 等俄语化标识及 `Ju_ASUS`、`Sun1`/`Sun2`、`Tad` 等设备标识）
* **涉事软件与样本**：
  * **核心模块与伪装组件**：第一阶段启动模块 `com.android.network.irc.apk`（支持 IRC 控端与组件投放）；第二阶段主控模块 `bdatas.apk`（包名 `com.android.system.bdata`，含 `DataService`、`ActionReceiver`）；配套提权与系统配置工具 `supersu.apk`（`eu.chainfire.supersu`）、`supersu.cfg`/`supersu.cfg.ju`/`supersu.cfg.old`、`246.us`/`us.x`、`bb.txt`（BusyBox v1.26.2）、`run-as.x`/`run-as.y`、`bdata.xml`（Doze 电池优化白名单配置），以及用于研究/匹配 ASUS 设备的固件系统组件 `MobileManagerService.apk`
  * **签名证书**：① `CN=Ron`（序列号 `0x76607c02`，有效期 `2016-08-30` 至 `2041-08-24`）；② `CN=Sun`（序列号 `0x6a0d1fec`，有效期 `2016-05-16` 至 `2041-05-10`）
  * **基础设施与 C2**：Russian Ucoz 免费主机 FTP 服务器 `ftp://213.174.157[.]151/`；默认 IRC 服务器 `irc.freenode.net:6667`（控制者昵称默认 `ISeency`）；硬编码 Gmail 邮箱（通过 `Cmd` 文件夹下发指令并接收回传附件）
  * **样本 MD5 哈希**：`9e005144ea1a583531f86663a5f14607`（Module 1，`CN=Ron`）、`18abe28730c53de6d9e4786c7765c3d8`（Module 2 v2.0，`CN=Ron`）、`9ffc350ef94ef840728564846f2802b0`（Module 2 v2.51sun，`CN=Sun`）、`6c246bbb40b7c6e75c60a55c0da9e2f2`（Module 2 v2.96s）、`7c8a12e56e3e03938788b26b84b80bd6`（Module 2 v3.09s）、`bde7847487125084f9e03f2b6b05adc3`（Module 2 v3.12s）、`2560942bb50ee6e6f55afc495d238a12`（Module 2 v3.18s）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：目标接触与初始植入

* **行为序列与强迫交互**：
  1. 卡巴斯基在调查感染途径时未发现鱼叉式钓鱼等常规远程投放证据，结合样本内置仅面向操作员手动控制的隐藏拨号菜单，判定攻击者系通过**物理接触受害者设备**完成初始手动安装。
  2. 操作员在目标设备本地植入第一阶段启动模块（`com.android.network.irc.apk`），或可通过在被感染设备上拨打硬编码号码 `9909` 直接拉起隐藏控制台 Activity 查看运行日志并输入执行指令；随后亦可借助隐藏图标指令（`@hide`）抹除桌面可见入口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（卡巴斯基报告指出该样本主要通过物理接触设备手动植入并配备 `9909` 隐藏操作员菜单，未发现钓鱼诱骗页面）。

#### 阶段 2：多组件投放、Root 提权配置与 Doze 休眠绕过

* **行为序列与强迫交互**：
  1. 启动模块连接默认 IRC 服务器（`irc.freenode.net:6667`）接收 `@install` 等控制指令，或通过邮箱 `Cmd` 文件夹解析邮件附件载荷，经由 `busybox ftpget` 从 Ucoz FTP 服务器（`ftp://213.174.157[.]151/`）拉取主控模块 `bdatas.apk`、SuperSU 配置及提权二进制文件。
  2. 若设备具备 Root 条件（或配合 FTP 上的 `supersu.cfg` 静默授权配置），木马调用 `SU.executeShellDelayed` 将 `/system` 重新挂载为可读写，并将新组件复制至 `/system/priv-app/` 系统特权目录以获取持久化高危能力。
  3. 为防止 Android 系统的 Doze 省电机制冻结后台服务，木马配套部署 `bdata.xml` 至 `/system/etc/sysconfig/`，将自身组件加入系统电池优化白名单；同时配合 `tk0` 指令关闭屏幕亮度、静音、禁用锁屏（Keyguard）并持有 WakeLock 在息屏状态下持续运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：BusyGasper @install 指令反编译代码，通过 busybox ftpget 下载组件并利用 SU 提权挂载 /system 复制到 /system/priv-app/](../../../../assets/report_screenshots/p1_perm/securelist-com-24a9901dd2_d211b686.png)

#### 阶段 3：隐形悬浮层触控监听、局部截屏键盘记录与传感器反侦察

* **行为序列与强迫交互**：
  1. 激活后，主控模块在系统顶层窗口中创建一个参数全隐藏的 `TextView` 悬浮视图，并挂载 `onTouchListener` 捕获每一次用户屏幕点击的物理坐标。
  2. 该监听器内置敏感界面白名单（`ui.ConversationActivity`、`ui.ConversationListActivity`、`SemcInCallScreen`、`Quadrapop`、`SocialPhonebookActivity`），通过将触控坐标与硬编码键位布局比对推算用户输入字符，并在命中预设指令时对被点击的屏幕局部区域直接截图（MITRE ATT&CK Mobile `T1513`）。
  3. 两个模块之间通过 `ACTION_IRC_CMD` 与 `ACTION_BDATA_CMD` 等自定义 Intent 广播协同调度，并持续监听加速度计等设备运动传感器（计算设备移动速度）；一旦用户拿起手机触发运动事件，木马即执行 `tk1` 恢复设备状态并调用 `input keyevent 3` 模拟按下 Home 键最小化当前活动窗口，避免用户察觉异常。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：BusyGasper 主模块 com.android.system.bdata 与启动模块 com.android.network.irc 之间的 Intent 广播联动关系图](../../../../assets/report_screenshots/p1_perm/securelist-com-24a9901dd2_9735633c.png)

#### 阶段 4：即时通讯/敏感数据窃取与多通道外传

* **行为序列与强迫交互**：
  1. 木马支持约 100 条控制指令（以 `#` 作为分隔符），除常规基站定位（`ldata`）、GPS 定位（`gdata`）、通话记录、拍照、录音（默认 2 分钟）、录像及短信收发/清空外，重点监控并导出 Facebook（`f.db`）、Viber（`v.db`）、WhatsApp（`w.db`）与 Telegram 缓存数据库中的聊天记录。
  2. 所有操作日志写入 `lock` 文件，连同窃取的 `sqlite3` 数据库和局部截图通过 FTP（`Ifr`/`Ifs`、`zfp`/`zfg`）上传，或以设备 UID 为主题发送至攻击者 Gmail 邮箱；受害者数据中甚至包含余额超过 10,000 美元的银行短信记录，但报告指出该攻击者并未直接转移资金，核心意图为持续监控与情报窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **隐形触控截屏键盘记录**：主模块在创建顶层窗口时设置全隐藏 `WindowManager.LayoutParams` 并向 `TextView` 绑定 `onTouchListener`，仅在匹配会话或拨号界面白名单时记录坐标映射字符，并按需截取点击坐标周围区域图像。
* **Doze 白名单与系统级持久驻留**：通过 `/system/etc/sysconfig/bdata.xml` 声明电池优化豁免名单，并利用 `supersu.cfg` 免交互授权自身及 BusyBox 执行高权限 Shell。
* **多通道 C2 与紧急唤醒机制**：同时支持 IRC（`IRCService`）、FTP（`CMDS<ID>.txt` 任务文件）、Gmail `Cmd` 文件夹解析及特定短信魔数字符串（`" 2736428734"`、`" 7238742800"`）触发批量初始化指令；通过监测传感器运动状态配合 `tk0`/`tk1` 与 `input keyevent 3` 实现用户拿起手机即刻隐身的反发现机制。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [BusyGasper: The Unfriendly Android Spy with Sensor & Tap-Coordinate Keylogging - Securelist](https://securelist.com/busygasper-the-unfriendly-spy/87627)
  * [MITRE ATT&CK Mobile T1513: BusyGasper Tap-Area Screenshot Capture](https://attack.mitre.org/techniques/T1513)
