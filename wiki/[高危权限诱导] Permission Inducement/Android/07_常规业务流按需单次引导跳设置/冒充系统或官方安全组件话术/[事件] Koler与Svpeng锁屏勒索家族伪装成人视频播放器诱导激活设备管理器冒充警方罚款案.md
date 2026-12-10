# [事件] Koler与Lockerpin等安卓锁屏勒索家族伪装成人视频播放器诱导激活设备管理器冒充警方罚款案

* **攻击类型**：高危权限诱导（点击劫持激活设备管理器 / 冒充执法机关锁屏勒索）
* **活跃时间与地区**：2013 年中–2017 年底（Koler 于 2014 年上半年至 5 月集中爆发；Lockerpin 于 2015 年 8 月发现；DoubleLocker 于 2017 年 10 月发现） · 俄罗斯、乌克兰、美国、英国及全球（Android）
  * **规模与涉案金额**：Android 勒索软件检出量于 2016 年上半年达到峰值；`FakeAV.E` 索要 `100` 美元罚款，`Simplocker.I` 索要 `200–500` 美元 MoneyPak 充值券，`Koler` 索要 `300` 美元赎金，`Lockerpin` 索要 `500` 美元赎金，`DoubleLocker` 索要 `0.0130 BTC`（发现时约合 `54` 美元）。
* **涉事软件与样本**：
  * **恶意家族**：`Android.Trojan.Koler.A`（ESET 命名为 `Android/Koler` / `Android/Locker`）、`Android/Lockerpin`、`Android/Simplocker`（含 `Simplocker.A` / `Simplocker.I`）、`Android/FakeAV.B`（`Android Defender`）、`Android/FakeAV.E`、`Android/DoubleLocker`（上述公开报道未披露独立包名或 SHA-256 哈希）。
  * **伪装载体**：成人视频播放器/专用解码驱动（`Koler`、`Lockerpin`）、`PornHub` 移动应用与 `Avast` 安全应用（`FakeAV.E`）、`Adobe Flash Player`（`DoubleLocker`）。
  * **高危权限与系统组件**：Android 设备管理器（`Device Administrator`）特权、无障碍服务（`Accessibility Services`，`DoubleLocker`）、默认桌面应用权限（Home application）、`com.android.settings` 进程对抗与锁屏 PIN 修改能力。
  * **C2 与通信通道**：HTTP（常规）、XMPP（Jabber）、Tor `.onion` 域名（`Simplocker` 后期变体），及部分家族采用 Google Cloud Messaging / Baidu Cloud Push / 短信 / Twitter 账号控制。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：成人站点诱导侧载伪装播放器或解码器（接触与引流）

* **行为序列与强迫交互**：
  1. **成人站弹窗诱骗（Koler / Lockerpin）**：受害者在浏览色情或被入侵站点时，网页弹出诱导提示，伪装成观看成人受限视频所需的“专用视频播放器/驱动”（`Koler`）或成人视频应用（`Lockerpin`），借用户观看心理诱导在系统设置中开启“允许来自未知来源的应用”并下载侧载 APK。
  2. **多段伪装与下载器规避（FakeAV.E / Simplocker）**：`FakeAV.E` 先伪装为 `PornHub` 移动应用，安装后又冒用 `Avast` 杀毒软件名义谎称查出大量病毒威胁要求购买“完整版”；`Simplocker` 除伪装热门应用外，还借助木马下载器通过服务端跳转链接分发载荷，以绕过 Google Play Bouncer 应用扫描。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `Koler` 在用户浏览成人网站时弹出界面，伪装成协助观看 X 级成人视频的专用驱动（"pretending to be a driver to help you watch x-rated adult videos"），诱导用户放行并安装 APK。
> * `FakeAV.E` 伪装成 `Avast` 安全应用宣称设备检出大量威胁，唯有购买应用「完整版（"full version"）」方可清除。

#### 阶段 2：诱导或点击劫持激活“设备管理器”特权（诱导授权与拆盾）

* **行为序列与强迫交互**：
  1. **直接弹窗索权与强绑功能（早期 Locker / Simplocker）**：应用启动后直接弹出系统“设备管理器（Device Administrator）”授权请求，或借助功能伪装诱使受害者手动激活管理权限。
  2. **透明遮罩点击劫持（Lockerpin Tap-jacking）**：`Lockerpin` 在系统“设备管理器”激活确认框上方覆盖一层伪装为 `"Update patch installation"`（更新补丁安装）的诱骗窗口，将看似无害的 `"Continue"` 按钮精准叠放在底层系统的 `"Activate"`（激活）按钮坐标之上，诱使用户在不知情下点击并授予设备管理器最高权限。
  3. **无障碍链式自授（DoubleLocker）**：伪装为 `Adobe Flash Player` 的 `DoubleLocker` 率先引导开启无障碍服务，随后利用无障碍权限自动点击激活设备管理器并将自身设为默认桌面（Home application）。
* **真实诱骗原话 / 界面文案**：

> **【点击劫持覆盖层界面文案（Lockerpin）】**
> * `"Update patch installation"` / `"Continue"`（"更新补丁安装" / "继续"——覆盖于系统设备管理器 `"Activate"` 激活按钮正上方诱导误触）

#### 阶段 3：锁屏阻断、随机改密与防卸载对抗（端内强迫交互与锁定）

* **行为序列与强迫交互**：
  1. **反撤销与反查杀回环（Lockerpin）**：借助设备管理器特权使常规卸载按钮灰化失效；一旦受害者试图进入设置取消设备管理器授权，`Lockerpin` 注册的回调函数会立即重新激活权限，并试图强行终止系统设置进程 `com.android.settings` 及三款安全软件进程（ESET Mobile Security、Avast、Dr. Web）。
  2. **高频置顶或强制改写系统 PIN 锁机**：`Koler` 等早期锁屏勒索软件通过无限循环将全屏勒索页强制拉回前台阻止退出；`Lockerpin` 与 `DoubleLocker` 则直接滥用设备管理器权限将系统锁屏 PIN 篡改为随机数字（且不回传攻击者），令受害者无法解锁设备。
  3. **前置摄像头采集威慑**：`Simplocker.I` 与部分 `Android/Locker` 变体在锁屏界面实时调用并展示设备摄像头拍摄画面，配合执法指控文案制造心理恐慌。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段独立弹窗话术（以无限置顶锁屏页面与篡改系统 PIN 为主）。

#### 阶段 4：基于地理定位定制假冒警方罚单与赎金收割（窃密与收割）

* **行为序列与强迫交互**：
  1. **IMEI 上报与 Geo-IP 本地化定制**：木马将设备 IMEI 回传攻击者，并根据 IP 地理定位动态切换对应国家执法机构标识与法律条文——2014 年初早期变体面向俄语用户（`Simplocker` 早期要求支付乌克兰格里夫纳），随后扩展至美国（冒充 FBI 国防部 / 美国网络犯罪中心）、英国（冒充伦敦大都会警察局 Metropolitan Police）等英语地区。
  2. **虚假违法指控与加密恐吓变现**：全屏弹出伪造警方通知，指控受害者浏览、持有或传播儿童色情、兽交、强奸等违禁内容并谎称设备文件已被加密（注：`Koler` 实际并不具备文件加密权限，仅锁死屏幕；而 `Simplocker` 后期变体与 `DoubleLocker` 确实会加密 SD 卡或主存储文件）。借此勒索 `$100`（`FakeAV.E`）、`$200–$500` MoneyPak 充值券（`Simplocker.I`）、`$300`（`Koler`）、`$500`（`Lockerpin`）或 `0.0130 BTC`（`DoubleLocker`）。
* **真实诱骗原话 / 界面文案**：

> **【Koler 美国地区假冒 FBI 锁屏勒索全屏原文】**
> * `"ATTENTION! Your phone has been blocked for safety reasons listed below. All the actions performed on this phone are fixed. All your files are encrypted. CONDUCTED AUDIO AND VIDEO. You are accused of viewing/storage and/or dissemination of banned pornography (child pornography/zoophilia/rape etc). You have violated World Declaration on non-proliferation of child pornography. You are accused of committing the crime envisaged by Article 161 of United States of America criminal law."`（"注意！出于以下安全原因，您的手机已被锁定。本机上的所有操作均已记录。您的所有文件均已加密。已进行音频与视频取证。您被指控浏览、存储和/或传播违禁色情内容（儿童色情/兽交/强奸等），违反了《世界反对扩散儿童色情宣言》，涉嫌触犯《美利坚合众国刑法》第 161 条规定的罪行。"）
>
> **【FakeAV.E 假冒警方罚单原文片段】**
> * `"avoid other legal consequences"`（"避免其他法律后果"——要求支付 100 美元罚款以解锁设备）

---

### 真实样本静态逆向与代码对抗特征

* **从纯界面循环到系统锁屏与无障碍接管的演化**：早期 `Koler` / `Locker` 家族仅依赖反复拉起全屏 Activity 阻断交互，且不具备实际文件加密能力（可通过安全模式或 ADB 卸载）；`Lockerpin` 引入透明覆盖点击劫持（Tap-jacking）获取设备管理器权限，并通过回调自恢复、`com.android.settings` 与安全进程查杀及随机 4 位系统 PIN 改写大幅抬高清除门槛；`DoubleLocker` 进一步结合无障碍服务实现设备管理器自授、默认桌面劫持与 AES 文件加密（`.cryeye`）。
* **隐蔽载荷投递与通信协议演化**：`Simplocker` 等家族将加密载荷深埋于 `assets` 目录或借助下载器服务端重定向规避应用市场静态扫描；后期引入 XMPP（Jabber）及 Tor `.onion` 域名替代明文 HTTP，并将早期硬编码明文解密密钥升级为 C2 下发独立加密密钥。
* **端侧防御启示**：拦截“非官方来源影音/补丁类 APK → 界面覆盖层叠加于系统设备管理器激活页（Tap-jacking）→ 异常调用 `lockNow` / 重设锁屏 PIN 或阻断设置页进程”的跨层交互链，阻断未经显式确认的设备管理特权授予。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Bitdefender: Koler Android malware demands $300 ransom from its victims](https://www.bitdefender.com/en-us/blog/hotforsecurity/koler-android-malware-demands-300-ransom-from-its-victims)
  * [ESET Whitepaper: Android Ransomware - From Android Defender to DoubleLocker](https://web-assets.esetstatic.com/wls/2018/02/Android_Ransomware_From_Android_Defender_to_Doublelocker.pdf)
