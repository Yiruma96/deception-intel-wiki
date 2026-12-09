# [事件] Viking Horde伪装Google Play热门休闲手游Viking Jump诱导安装构建代理点击与Root防删僵尸网络案

* **攻击类型**：高危权限诱导 · 官方应用商店恶意手游与工具伪装、移动端匿名代理僵尸网络（广告点击欺诈 / 潜在 DDoS 与短信滥用）及 Root 级防卸载驻留
* **活跃时间与地区**：2016 年 3 月 29 日（最早样本 `Wi-Fi Plus` 上架）至 2016 年 5 月（主力样本 `Viking Jump` 于 4 月 15 日上架，Check Point 于 5 月 5 日通报谷歌并于 5 月 9 日公开披露） · 全球多国受影响（C2 观测覆盖包括美国 T-Mobile 在内的全球多地移动终端） · 至少 5 款感染应用绕过 Google Play 审核，主力手游 `Viking Jump` 下载量达 50,000–100,000 次并在部分地区位居免费榜前列，多个 C2 节点各控制数百台受感染终端
* **涉事软件与样本**：恶意僵尸网络家族 `Viking Horde`；伪装应用与包名：`Viking Jump`（`com.Jump.vikingJump`）、`Wi-Fi Plus`（`com.esoft.wifiplus`）、`Simple 2048`（`com.fa.simple2048`）、`Memory Booster`（`Com.g.o.speed.memboost`）、`Parrot Copter`（`Com.f.a.android.flyingcopters`）及关联包 `com.android.wifiman`；隐藏防删替身包 `com.android.security`；核心恶意组件 `app_exec`、`app_exec_watch_dog`；C2 服务器域名：`www[.]adautoexchange[.]com`、`www[.]adexchng[.]com`、`www[.]adexchnge[.]com`、`www[.]adexchangetech[.]com`；受感染二进制 SHA-256：`85e6d5b3569e5b22a16245215a2f31df1ea3a1eb4d53b4c286a6ad2a46517b0c`、`254c1f16c8aa4c4c033e925b629d9a74ccb76ebf76204df7807b84a593f38dc0`、`ebfef80c85264250b0e413f04d2fbf9e66f0e6fd6b955e281dba70d536139619`、`10d9fdbe9ae31a290575263db76a56a601301f2c2089ac9d2581c9289a24998a`、`a13abb024863dc770f7e3e5710435899d221400a1b405a8dd9fd12f62c4971de`、`1dd08afbf8a9e5f101f7ea4550602c40d1050517abfff11aaeb9a90e1b2caea1`、`e284a7329066e171c88c98be9118b2dce4e121b98aa418ae6232eaf5fd3ad521`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装热门休闲手游与系统工具绕过官方商店上架

* **行为序列与强迫交互**：
  1. 攻击者将恶意载荷嵌入休闲跳跃手游（`Viking Jump`）、益智游戏（`Simple 2048`、`Parrot Copter`）及清理/网络辅助工具（`Wi-Fi Plus`、`Memory Booster`）中，绕过 Google Play 恶意扫描机制陆续上架。
  2. 其中 `Viking Jump` 借热门免费榜单曝光迅速获取 5 万至 10 万次安装，诱导普通玩家从官方渠道放心下载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：正常游戏前台掩护、目录外隐蔽落盘与 Root 探测

* **行为序列与强迫交互**：
  1. 玩家启动应用正常游玩时，应用在后台向自身私有目录外部（非 Root 写入 SD 卡，Root 写入 `root/data`）释放多组以伪系统名称随机命名的组件（如 `core.bin`、`clib.so`、`android.bin`、`update.bin`），混淆排查视线。
  2. 应用随后探测设备 Root 状态并在部分设备上触发异常 Root 权限申请（多名用户在商店差评中反映应用异常索要 Root 权限与可疑行为），依据权限等级切换两种运行模式：非 Root 设备通过 JNI 将 `app_exec` 作为共享库加载运行；Root 设备则独立启动通信守护进程 `app_exec` 与监视进程 `app_exec_watch_dog`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：C2 建连、构建匿名代理隧道实施广告欺诈与恶意滥用

* **行为序列与强迫交互**：
  1. 无论设备是否 Root，`app_exec` 均与 C2 服务器建立持久 TCP 连接，每 10 秒发送 5 字节心跳包，并周期性上报电池电量、网络连接类型、手机号码、系统版本与 GPS 坐标等设备画像。
  2. 收到 C2 下发的 `create_proxy` 指令（含两个目标 IP 与端口）后，组件在本地建立双 Socket 转发通道，将受害手机转化为僵尸网络匿名代理节点，借真实移动端分布式 IP 模拟广告点击以绕过广告联盟反欺诈检测；用户评论还反映其涉及扣费短信发送，且代理网络可用于发起 DDoS、垃圾信息投递与二次恶意软件分发。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：Root 级防卸载互锁守护与任意远程代码更新

* **行为序列与强迫交互**：
  1. 在已 Root 设备上，若受害者察觉异常并手动卸载主游戏应用，`app_exec` 监测到卸载事件后立即解密并静默安装隐藏副本 `com.android.security`，配置开机自启并完整继承原有僵尸网络能力，导致用户无法常规清除。
  2. `app_exec_watch_dog` 同步监控 `app_exec` 进程存活与 `/data` 目录下的 `app_exec_update` 更新包：一旦通信进程被删即自动恢复，一旦 C2 下发新二进制则直接替换执行，使攻击者具备持久的远程任意代码投递与升级控制权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **伪系统命名与分权限双模驻留**：样本摒弃单 APK 内静默驻留，转而在外部路径释放伪装为系统文件的随机名二进制与共享配置文件；非 Root 场景依赖 JNI 桥接原生代码维持代理转发，Root 场景则拆分为 `app_exec` 与 `app_exec_watch_dog` 双进程互锁，结合隐藏包 `com.android.security` 形成抗卸载闭环。
* **代理转发与模块化热更新机制**：通过轻量双 Socket 代理实现“恶意软件即服务（MaaS）”式流量中继，掩盖攻击者真实源 IP；高权限设备下的解耦式热更新架构（下载与替换分属双进程）允许远端随时切换恶意载荷，大幅扩展破坏边界。
* **端侧防御要点**：移动安全引擎应重点识别休闲游戏及轻量工具非业务相关的 Root 权限请求、应用目录外写入可执行二进制、后台代理转发 Socket 行为以及系统分区静默注册伪装包等高危特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Viking Horde: A New Type of Android Malware on Google Play](https://blog.checkpoint.com/research/viking-horde-a-new-type-of-android-malware-on-google-play)
* 本地真实样本总库归档（SHA-256 `254c1f16c8aa4c4c033e925b629d9a74ccb76ebf76204df7807b84a593f38dc0`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_254c1f16c8aa4c4c033e925b629d9a74ccb76ebf76204df7807b84a593f38dc0.zip`；静态特征：RECEIVE_BOOT_COMPLETED
