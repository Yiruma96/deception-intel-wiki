# [事件] DEFENSOR ID零敏感静态权限上架官方商店仅靠诱导开启无障碍服务窃取网银凭据与双因素口令

* **攻击类型**：Android 银行木马（Banking Trojan / Spyware）/ 官方应用商店（Google Play）隐蔽渗透 + 极简静态权限面规避审查 + 诱导单步开启无障碍服务（Accessibility Service）+ 系统息屏超时篡改 + 全局窗口文本读取与远程点击盗刷
* **活跃时间与地区**：2020 年 2 月 3 日首次发布上架 Google Play，2020 年 5 月 6 日更新至 v1.4；ESET Research 于 2020 年 5 月 16 日向 Google 举报，2020 年 5 月 19 日从 Google Play 下架，2020 年 5 月 22 日公开披露 · 巴西（以葡萄牙语版本为主并仿冒巴西本地知名反欺诈安全组件，同时上架无地理与语言限制的英文版本） · 定量指标：下架前 Google Play 页面显示下载量为 `10+`；上架至下架前 Google Play 防护机制（含 App Defense Alliance 成员检测引擎）及 VirusTotal 全部安全厂商检出率为 `0`；攻击者未设置身份验证的远程数据库泄露了约 `60` 台受感染设备的最近一次活动记录；木马支持 `17` 条远程指令。
* **涉事软件与样本**：
  * **恶意家族**：ESET 检出命名 `Android/Spy.BanBra.A`
  * **涉事应用、包名与哈希**：
    * `DEFENSOR ID`（v1.4，包名：`com.secure.protect.world`，SHA-1：`F17AEBC741957AA21CFE7C7D7BAEC0900E863F61`；开发者名：`GAS Brazil`，上架分类：`Education`，仿冒巴西多家银行要求电脑端安装的知名反欺诈安全软件 `GAS Tecnologia`）
    * 关联同类恶意应用 `Defensor Digital`（包名：`com.brazil.android.free`，SHA-1：`EA069A5C96DC1DB0715923EB68192FD325F3D3CE`，共用同一 C2 服务器，分析前已从 Google Play 移除）
  * **C2 通道**：使用 Firebase Cloud Messaging（FCM）作为 C2 通道，配合未设置访问鉴权的远程数据库留存窃取数据
  * **诱导授予的权限**：允许修改系统设置（Allow modify system settings）、允许在其他应用上层显示（Permit drawing over other apps）、激活无障碍服务（Activate accessibility services）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（极简权限面过审上架 Google Play 并蹭用银行安全品牌）

* **行为序列与强迫交互**：
  1. 攻击者剥离除无障碍服务滥用之外的其余所有传统恶意功能与敏感静态权限组合，使 `DEFENSOR ID` 在 Google Play 上架审核机制（包括 App Defense Alliance 成员引擎）与 VirusTotal 所有安全引擎下均实现零报毒过审。
  2. 应用以 `GAS Brazil` 为开发者名义上架 Google Play 的 `Education`（教育）分类，名称与品牌暗示与巴西银行业广泛使用的反欺诈软件 `GAS Tecnologia` 存在关联，并通过葡萄牙语（及英文）商店介绍承诺为个人与企业用户的应用提供更强防护与端到端加密。
* **真实诱骗原话 / 界面文案**：

> **【Google Play 商店葡萄牙语简介（ESET 英文译文）】**
> * `"Your new Defensor app available for: / Individuals / Legal entities / From now on you will have more protection when using your applications, encryption for end-to-end users"`（您的新版 Defensor 应用现已面向个人与法人实体推出：从现在起，您在使用应用程序时将获得更多保护与面向端到端用户的加密防护）

#### 阶段 2：诱导进入与下载/侧载（官方应用商店直接下载安装）

* **行为序列与强迫交互**：
  1. 受害者因信任官方应用商店（Google Play）及仿冒的银行反欺诈安全定位，直接点击安装 `DEFENSOR ID`（至下架前累计达成 10+ 次安装）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外下载提示文案。

#### 阶段 3：端内强迫交互与权限授权 / 凭据输入（单步关键诱导开启无障碍与修改系统设置）

* **行为序列与强迫交互**：
  1. 应用安装后仅需受害者完成一次关键授权操作即可释放全部恶意能力——启动后依次弹出权限请求界面，引导受害者授予三项权限：允许修改系统设置（Modify system settings）、允许在其他应用上层绘制（Drawing over other apps）以及激活无障碍服务（Accessibility Services）。
  2. 为确保设备重启后持续驻留，木马利用已激活的无障碍服务在系统开机后自动拉起自身。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 应用启动后连续向用户请求三项系统授权：允许修改系统设置、允许在其他应用上层显示以及激活无障碍服务；完成授权后即处于全功能激活状态。

#### 阶段 4：窃密、盗刷与收割（10 分钟防息屏窗口、实时抓取网银/邮件/2FA 口令与远程点击转账）

* **行为序列与强迫交互**：
  1. **篡改息屏超时争取远程操作窗口**：获得“修改系统设置”权限后，木马将设备自动息屏时间（screen off time-out）修改为 `10 分钟`；除非受害者主动按物理电源键锁屏，否则攻击者将获得充裕的未锁屏窗口期执行远程操控。
  2. **全局窗口文本秒级窃取**：滥用无障碍服务读取受害者打开的任意应用中显示的全部文本并实时回传至远程数据库。ESET 利用未鉴权泄露数据库实测证实：在银行应用内输入的登录凭据会立即出现在攻击者数据库中；在邮件客户端输入的测试正文在 `1 秒内` 即上传至服务器；Google Authenticator 界面生成的双因素认证（2FA）动态口令亦被完整读取捕获（报告指出该机制同样可窃取加密货币私钥与短信）。
  3. **17 条指令远程拉起应用并模拟点击转账**：攻击者通过 Firebase Cloud Messaging（FCM）获取本机已安装应用列表并下发 17 条远程指令，可远程启动受害者设备上的任意指定应用（如网银客户端）、卸载应用或直接代为执行点击/轻触及文本输入操作（如远程发起电汇转账）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **极简攻击面规避策略（Single-Vector Accessibility Abuse）**：
  * 与传统同时申请读短信、悬浮窗注入、动态加载等多重高危权限的银行木马不同，`DEFENSOR ID` 刻意削减所有额外恶意功能模块与敏感静态权限组合，仅保留无障碍服务滥用作为单一核心能力，从而绕过静态规则与商店多引擎关联检测（上架至 2020 年 5 月 19 日下架前 VirusTotal 检出率为 `0`）。
* **C2 与系统配置对抗机制**：
  * 使用 Firebase Cloud Messaging（FCM）作为 C2 指令下发信道，支持 17 条远程指令（含获取已安装应用列表、启动指定应用、远程点击/输入、卸载应用等）。
  * 利用 `Modify system settings` 权限篡改设备 `screen off time-out` 至 10 分钟以规避锁屏阻断（一旦设备真正锁屏则无法远程解锁）；并依靠已激活的无障碍服务实现开机自恢复驻留。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Insidious Android malware gives up all malicious features but one to gain stealth - ESET Research](https://www.welivesecurity.com/2020/05/22/insidious-android-malware-gives-up-all-malicious-features-but-one-gain-stealth)
