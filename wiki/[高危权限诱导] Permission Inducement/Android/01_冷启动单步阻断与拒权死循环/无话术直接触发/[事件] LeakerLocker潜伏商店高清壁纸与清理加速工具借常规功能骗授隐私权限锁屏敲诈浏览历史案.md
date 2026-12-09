# [事件] LeakerLocker潜伏商店高清壁纸与清理加速工具借常规功能骗授隐私权限锁屏敲诈浏览历史案

* **攻击类型**：Android 无加密隐私勒索木马（Doxware / 无加密锁屏敲诈） · 官方应用商店刷评上架 + 常规工具权限滥用 + 锁定主屏并以回显本地隐私威胁群发索要信用卡赎金
* **活跃时间与地区**：2017 年 7 月 7 日由 McAfee Mobile Malware Research 团队公开披露（两款涉事应用分别于当年 4 月 7 日与 6 月 28 日更新） · 全球（通过 Google Play 官方商店分发） · `Wallpapers Blur HD` 下载量 **5,000–10,000 次**（评分 3.6），`Booster & Cleaner Pro` 下载量 **1,000–5,000 次**（刷出 **4.5 星**好评），累计覆盖约 **6,000–15,000 次**安装
* **涉事软件与样本**：
  * **恶意家族**：`Android/Ransom.LeakerLocker.A!Pkg`（简称 `LeakerLocker`）
  * **Google Play 伪装应用**：`Wallpapers Blur HD`、`Booster & Cleaner Pro`（关联包名组件 `com.robocleansoft.boostvsclean`）
  * **恶意组件与权限**：接收器 `com.robocleansoft.boostvsclean.receivers.BoorReceiver`、定时调度 `AlarmManager`、勒索界面 `com.robocleansoft.boostvsclean.AdActivity`、内嵌脚本 `jpus.js`（WebView JavaScript 接口）；安装阶段索取通话、读写与发送短信、通讯录、Chrome 浏览历史、邮件地址及相机图片读取权限
  * **控制与支付 URL**：`hxxp://updatmaster.top/click.php?cnv_id`、`http://goupdate.bid/click.php?cnv_id=`（支付 URL 及目标收款卡号由服务端动态下发）
  * **SHA-256 哈希**：
    * `A485F69D5E8EFEE151BF58DBDD9200B225C1CF2FF452C830AF062A73B5F3EC97`
    * `CD903FC02F88E45D01333B17AD077D9062316F289FDED74B5C8C1175FDCDB9D8`
    * `CB0A777E79BCEF4990159E1B6577649E1FCA632BFCA82CB619EEA0E4D7257E7B`
    * `B6BAE19379225086D90023F646E990456C49C92302CDABDCCBF8B43F8637083E`
    * `486F80EDFB1DEA13CDE87827B14491E93C189C26830B5350E31B07C787B29387`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：官方应用商店伪装上架与虚假刷评引流

* **行为序列与强迫交互**：
  1. 攻击者在 Google Play 上架 `Wallpapers Blur HD` 与 `Booster & Cleaner Pro` 两款表面具备正常功能的应用，其中 `Booster & Cleaner Pro` 借助虚假评论刷出 4.5 星高分吸引下载（部分警觉用户曾在商店评论区质疑壁纸应用为何索取通话、收发短信和通讯录权限）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：借常规优化功能诱导授予大范围隐私权限

* **行为序列与强迫交互**：
  1. 以 `Booster & Cleaner Pro` 为例，首次启动后向用户呈现标准的 Android 手机加速与清理界面。
  2. 利用用户对清理加速工具索取各类系统权限的习惯性妥协心理，诱使其在安装与运行阶段批准读取通讯录、通话记录、短信内容、Chrome 浏览历史及存储图片等高敏感权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：开机定时拉起恶意锁屏并回显私密数据敲诈

* **行为序列与强迫交互**：
  1. 设备开机完成后，广播接收器 `com.robocleansoft.boostvsclean.receivers.BoorReceiver` 初始化 `AlarmManager`，在满足条件时启动 `com.robocleansoft.boostvsclean.AdActivity` 锁定设备主屏幕（木马并不对用户本地文件进行加密）。
  2. 锁屏状态下拉起 `WebView`，调用 JavaScript 接口从本地随机读取受害者的邮箱地址、随机联系人、Chrome 浏览历史、部分短信与通话记录、一张相机照片及设备信息，通过 `jpus.js` 直接展示在勒索界面上。
  3. 界面宣称已暗中备份机主全部敏感隐私，勒索受害者支付“适度赎金”（a modest ransom），否则将把上述隐私资料群发泄露给其通讯录全部联系人。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 勒索界面声称已在未经授权的情况下将手机敏感信息备份，胁迫受害者支付“适度赎金”（`"a modest ransom"`），否则即将个人数据泄露发送给其通讯录联系人。

#### 阶段 4：信用卡赎金输入与服务端状态回显闭环

* **行为序列与强迫交互**：
  1. 受害者在勒索界面输入信用卡号并点击 `"Pay"` 按钮后，应用将卡号作为参数发送至从控制服务器下发的支付 URL（攻击者可在服务端动态更换目标收款卡号）。
  2. 根据支付校验返回结果，锁屏 WebView 向受害者展示隐私“已销毁”或“仍处于危险中”的心理施压文案。
* **真实诱骗原话 / 界面文案**：

> **【勒索支付页面按钮与校验反馈逐字原文】**
> * 支付按钮：`"Pay"`（支付）
> * 支付成功反馈：`"our [sic] personal data has been deleted from our servers and your privacy is secured."`（您的个人数据已从我们的服务器删除，您的隐私已安全。）
> * 支付失败反馈：`"No payment has been made yet. Your privacy is in danger."`（尚未完成付款。您的隐私正处于危险之中。）

---

### 真实样本静态逆向与代码对抗特征

* **纯权限滥用与心理威慑机制**：`LeakerLocker` 不依赖漏洞利用或底层提权，完全依托用户安装时主动授予的正常权限实现本地数据读取与主屏锁定；初始 APK 代码实际上并未将窃取的大量数据全量外传至服务器，而是通过本地随机采样后交由 `jpus.js` 在 `WebView` 中渲染展示，制造“数据已被备份待曝光”的恐吓效果。
* **持久化调度与动态 `.dex` 扩展**：依托 `BoorReceiver` 监听开机广播并通过 `AlarmManager` 拉起 `AdActivity` 保持锁屏压制；同时具备从控制服务器远程加载 `.dex` 代码的能力，可随时动态扩展实际外传窃密功能或在分析环境中主动停用以规避检测。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [LeakerLocker: Google Play Mobile Ransomware Extorts Users Over Private Data Without Encryption](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/leakerlocker-mobile-ransomware-acts-without-encryption)
